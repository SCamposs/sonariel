"""Exercise the real stdio client and HTTP core in an isolated profile."""
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import time

import psutil


def test_discovery_idle_shutdown_and_reconnect(tmp_path):
    job_id = "a" * 32
    profile = tmp_path / "profile"
    launcher = tmp_path / "launch.py"
    launcher.write_text(
        "import sys\n"
        "from sonariel import __main__ as entry\n"
        "entry.CORE_IDLE_SECONDS = 2\n"
        "entry.Service.external_heavy_process = lambda *args: True\n"
        "entry.launch_command = lambda mode: [sys.executable, __file__, mode]\n"
        "entry.main()\n",
        encoding="utf-8",
    )
    env = {**os.environ, "SONARIEL_HOME": str(profile), "PYTHONPATH": str(Path(__file__).resolve().parents[1] / "core")}
    command = [sys.executable, str(launcher)]
    with subprocess.Popen(
        [*command, "mcp"], env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        encoding="utf-8", text=True,
    ) as client:
        def call(method, params=None):
            client.stdin.write(json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}) + "\n")
            client.stdin.flush()
            return json.loads(client.stdout.readline())["result"]

        assert call("initialize", {"clientInfo": {"name": "Lifecycle test"}})["serverInfo"]["name"] == "sonariel"
        assert "sonariel_projects_list" in {tool["name"] for tool in call("tools/list")["tools"]}
        assert not profile.exists()

        registry = profile / "run/connection.json"

        def projects():
            result = call("tools/call", {"name": "sonariel_projects_list"})
            assert not result["isError"], result
            assert json.loads(result["content"][0]["text"]) == []

        projects()
        first = psutil.Process(json.loads(registry.read_text())["pid"])
        second = None
        try:
            with subprocess.Popen(
                [sys.executable, "-c", "import sys; sys.stdin.read()"],
                stdin=subprocess.PIPE,
            ) as desktop:
                subprocess.run(
                    [*command, "connection", "--desktop-pid", str(desktop.pid)],
                    env=env, check=True, capture_output=True, timeout=15,
                )
                time.sleep(3.5)
                assert first.is_running()
                desktop.communicate(timeout=5)
            first.wait(timeout=10)
            assert client.poll() is None
            projects()
            second = psutil.Process(json.loads(registry.read_text())["pid"])
            assert second.pid != first.pid
            # Exercise a persistent queued job without loading any audio engine.
            with sqlite3.connect(profile / "sonariel.sqlite3") as db:
                db.execute("INSERT INTO projects(id,name,context,created) VALUES ('p','Test','',0)")
                db.execute(
                    "INSERT INTO jobs(id,request_key,project_id,state,stage,params,created) "
                        "VALUES (?,'test-queue','p','queued','waiting','{}',0)", (job_id,)
                )
            time.sleep(3.5)
            assert second.is_running()
            cancelled = call("tools/call", {
                "name": "sonariel_job_cancel", "arguments": {"job_id": job_id},
            })
            assert not cancelled["isError"], cancelled
            second.wait(timeout=10)
        finally:
            client.stdin.close()
            client.wait(timeout=10)
            for core in (first, second):
                if core is not None and core.is_running():
                    core.terminate()
                    core.wait(timeout=10)
