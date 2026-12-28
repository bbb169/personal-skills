"""Run synthetic events against the packaged hook and the installed parser."""
import itertools
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

SOURCE = Path(__file__).resolve().parents[1]
PARSER = "prove_it-eedd8da702edcaa9523fa3e08aa592b5189566df"


def check(root, node, runtime):
    repo = root / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", repo], check=True)
    for name in ("hook.cjs", "ownership.cjs"):
        shutil.copy(SOURCE / "scripts" / name, root)
    shutil.copy(SOURCE / "instructions.txt", root)
    (root / PARSER).symlink_to(runtime / PARSER, target_is_directory=True)
    stub = root / "stub"
    stub.write_text("""#!/bin/sh
cat >> "$TMPDIR/calls"
echo endmarker >> "$TMPDIR/calls"
printf '%s\\n' "$VERDICT"
exit "$EXITCODE"
""")
    stub.chmod(0o700)
    config = json.loads((SOURCE / "config.example.json").read_text())
    config.update(allowedDirectories=[str(repo)], codexPath=str(stub),
                  gitPath=shutil.which("git"))
    (root / "config.json").write_text(json.dumps(config))
    ids = itertools.count()
    calls = root / "calls"

    def run(event, kind="Stop", verdict="PASS", exitcode=0, child="0"):
        env = dict(os.environ, TMPDIR=str(root), VERDICT=verdict,
                   EXITCODE=str(exitcode), PROVE_IT_REVIEW_CHILD=child)
        result = subprocess.run(
            [node, root / "hook.cjs"], env=env, cwd=root, check=True,
            input=json.dumps(dict(event, hook_event_name=kind)),
            capture_output=True, text=True, timeout=20)
        assert not result.stderr, result.stderr
        if not result.stdout:
            return ""
        output = json.loads(result.stdout)
        assert set(output) == {"decision", "reason"} and output["decision"] == "block"
        return output["reason"]

    def start():
        n = str(next(ids))
        event = dict(session_id="session" + n, turn_id="turn" + n, cwd=str(repo),
                     transcript_path=str(root / n), prompt="synthetic review")
        assert not run(event, "UserPromptSubmit")
        return event

    def stop(event, files, verdict="PASS", called=True, exitcode=0, conflict=False):
        changes = {}
        for name, count in files.items():
            data = ("# " + name + "\n") * count
            path = repo / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text(data + ("extra" if conflict else ""))
            changes[name] = dict(type="add", content=data)
        turn = event["turn_id"]
        events = [
            dict(type="session_meta", payload=dict(id=event["session_id"])),
            dict(type="event_msg", payload=dict(type="task_started", turn_id=turn)),
            dict(type="event_msg", payload=dict(type="patch_apply_end",
                 success=True, turn_id=turn, changes=changes))]
        Path(event["transcript_path"]).write_text("\n".join(map(json.dumps, events)))
        calls.write_text("")
        reason = run(event, verdict=verdict, exitcode=exitcode)
        assert calls.read_text().count("endmarker") == int(called), reason
        return reason

    a, b = start(), start()
    assert not stop(a, {"first.js": 50})
    assert not stop(b, {"second.js": 55, "third.js": 60, "small.js": 1, "skip.md": 70})
    body = calls.read_text()
    assert "first.js" not in body and "skip.md" not in body
    assert "second.js" in body and "small.js" in body
    assert not stop(start(), {"x.js": 30, "y.js": 30, "z.js": 49}, called=False)
    assert not stop(start(), {}, called=False)
    assert not stop(start(), {"only.md": 100}, called=False)
    assert "incomplete" in stop(start(), {"mixed.js": 50}, called=False, conflict=True)
    event = start()
    reason = stop(event, {"skip.js": 50}, "SKIP\nmissing some_context\ntoken=sample_value")
    assert "some_context" in reason and "sample_value" not in reason and "incomplete" in reason
    assert not run(dict(event, stop_hook_active=True))
    assert not run(event, child="1")
    assert "bad_file.js:7" in stop(start(), {"bad_file.js": 50}, "FAIL\nbad_file.js:7 bad sum")
    assert "incomplete" in stop(start(), {"error.js": 50}, exitcode=1)
    assert "incomplete" in stop(start(), {"unknown.js": 50}, "unclear")
    assert "incomplete" in run(start())
    assert not stop(start(), {".gitignore": 50})
    (repo / "nested").mkdir()
    (repo / "nested/.gitignore").write_text("*.js\n!keep.js\n")
    assert not stop(start(), {"nested/keep.js": 50, "nested/drop.js": 55})
    assert "keep.js" in calls.read_text() and "drop.js" not in calls.read_text()
    assert not list(root.glob("prove-it-*"))


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 3:
        sys.exit("Usage: python3 tests/check.py /path/to/node /path/to/hooks/prove-it-review")
    with tempfile.TemporaryDirectory() as directory:
        check(Path(directory).resolve(), Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
    print("Synthetic review hook checks passed.")
