"""Runtime identity must be safe to inspect and must reject mixed-version cores."""
import json
import os
import subprocess
import sys

import pytest

from sonariel import __version__
from sonariel import __main__ as entry


@pytest.mark.parametrize("expected,code", [(__version__, 0), ("0.2.0", 1)])
def test_identity_never_creates_profile(tmp_path, expected, code):
    home = tmp_path / "must-not-be-created"
    env = {**os.environ, "SONARIEL_HOME": str(home)}
    result = subprocess.run([sys.executable, "-m", "sonariel", "identity", "--expected-version", expected],
                            env=env, capture_output=True, text=True, timeout=15)
    assert result.returncode == code
    assert json.loads(result.stdout) == {"service": "Sonariel", "version": __version__}
    assert not home.exists()


@pytest.mark.parametrize("health", [
    {"service": "Sonariel", "version": "0.2.0"},
    {"service": "Other service", "version": __version__},
])
def test_connection_rejects_live_mismatch_without_launch_or_mutation(tmp_path, monkeypatch, health):
    run = tmp_path / "run"
    run.mkdir()
    registry = run / "connection.json"
    raw = json.dumps({"url": "http://127.0.0.1:12345", "token": "synthetic", "pid": 42})
    registry.write_text(raw)
    monkeypatch.setattr(entry, "data_home", lambda: tmp_path)
    class Response:
        status_code = 200
        def json(self): return health
    monkeypatch.setattr(entry.requests, "get", lambda *a, **k: Response())
    monkeypatch.setattr(entry.subprocess, "Popen", lambda *a, **k: pytest.fail("Must not launch a competing core"))
    with pytest.raises(RuntimeError, match="incompatível"):
        entry.connection()
    assert registry.read_text() == raw
    assert not (tmp_path / "logs").exists()


def test_connection_accepts_matching_version(tmp_path, monkeypatch):
    (tmp_path / "run").mkdir()
    info = {"url": "http://127.0.0.1:12345", "token": "synthetic", "pid": 42}
    (tmp_path / "run/connection.json").write_text(json.dumps(info))
    monkeypatch.setattr(entry, "data_home", lambda: tmp_path)
    class Response:
        status_code = 200
        def json(self): return {"service": "Sonariel", "version": __version__}
    monkeypatch.setattr(entry.requests, "get", lambda *a, **k: Response())
    assert entry.connection() == info
