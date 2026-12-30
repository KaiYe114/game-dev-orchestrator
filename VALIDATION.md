# Validation and limitations

The v0.2.0 skill was validated offline using 16 regression tests (route and work-management logic). These use synthetic input fixtures; they do not launch a game engine, authenticate to an external tool, or verify AI-generated art.

- Routing: engine/platform combinations, project dimensions, task-specific loading and warning/unknown cases.
- Project detection: fixture project markers and ambiguous detection.
- WBS: dependency status, ready/blocked tasks, required evidence, duplicate/missing IDs and cycle handling.
- Example profiles: run the helper against the provided synthetic examples.
- The scripts require only Python's standard library. No network, paid APIs, or project edits are needed for these tests.

```sh
python -m unittest discover -s skills/game-dev-orchestrator/scripts -p "test_*.py" -v
```

Not yet verified: end-to-end model compliance across clients; live editor integrations; full projects built, tested and shipped using this skill; actual token or latency reduction. This release is a workflow guide, not an engine plug-in. Verify current tools, official SDKs and store requirements as you use them.
