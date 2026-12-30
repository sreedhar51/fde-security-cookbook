"""Verify the workflow's preflight using a fake gh CLI, never the live API."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

import yaml

class PagesPreflightTests(unittest.TestCase):
    def test_metadata_states(self):
        workflow = yaml.safe_load(Path(".github/workflows/pages.yml").read_text())
        script = next(s["run"] for s in workflow["jobs"]["build"]["steps"] if s.get("id") == "pages")
        cases = [("true", "push", 0, "enabled=true", 0),
                 ("false", "push", 0, "enabled=false", 0),
                 ("false", "workflow_dispatch", 1, "enabled=false", 0),
                 ("null", "push", 1, "", 0),
                 ("", "push", 1, "", 1)]
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            gh = root / "gh"
            gh.write_text('#!/bin/bash\nprintf "%s\\n" "$MOCK_PAGES"\nexit "${MOCK_EXIT:-0}"\n')
            gh.chmod(0o755)
            for value, event, status, expected, api_exit in cases:
                with self.subTest(value=value, event=event, api_exit=api_exit):
                    output, summary = root / "out", root / "summary"
                    output.write_text("")
                    summary.write_text("")
                    env = {"PATH": d + ":" + os.defpath, "MOCK_PAGES": value,
                           "MOCK_EXIT": str(api_exit), "EVENT_NAME": event,
                           "GITHUB_REPOSITORY": "fixture/demo", "GITHUB_OUTPUT": str(output),
                           "GITHUB_STEP_SUMMARY": str(summary)}
                    proc = subprocess.run(["bash", "-e", "-o", "pipefail", "-c", script],
                                          env=env, capture_output=True, text=True, timeout=5)
                    self.assertEqual(proc.returncode, status)
                    self.assertEqual(output.read_text().strip(), expected)
                    if value == "false":
                        self.assertIn("deployment blocked", summary.read_text())
                        self.assertIn("::warning::", proc.stdout)

if __name__ == "__main__":
    unittest.main()
