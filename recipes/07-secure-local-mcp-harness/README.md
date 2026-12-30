# Lab 07 — Secure local MCP and bounded harness

[Full lab guide, architecture, setup, threat matrix and FDE acceptance exercise](../../docs/labs/local-mcp-harness.md).

Use a disposable Python 3.12 environment:
```bash
python -m pip install -r requirements-mcp-lab.txt
python -m unittest discover -s tests_mcp -v
python -m platform_lab.mcp_demo
```

Real MCP stdio client/server, fictional data and read-only operations. Do not use real credentials, remote endpoints or autonomous execution. See [limitations](../../docs/labs/local-mcp-harness.md#limitations-and-production-extension).
