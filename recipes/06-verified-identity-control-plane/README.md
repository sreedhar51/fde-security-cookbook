# Recipe 06 — Verified agent identity and auditable policy control plane

See the full [lab guide](../../docs/labs/identity-control-plane.md) for architecture, trust assumptions, test matrix and customer acceptance evidence.

From the repository root in a disposable Python 3.11+ virtual environment:

```bash
python -m pip install -r requirements-identity-lab.txt
python -m unittest discover -s tests_identity -v
python -m platform_lab.control_plane_demo
```

Local test tokens and shared key are ephemeral. No actual identity provider, network service, external tools or production controls are implemented.
