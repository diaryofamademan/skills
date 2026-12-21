# Playbook regression checks

Run `python3 scripts/check-playbook.py` and `python3 -m unittest discover -s tests -v` from the repository root. These tests need no network, credentials, or models. They validate version parity, routing fixture coverage and order, and scanner report handling. They do not claim to test model behavior.

For a behavioral spot check, run each input in [routing fixtures](fixtures/routing.json) through a fresh chat against this exact commit. Use synthetic inputs and mock actions; do not send, upload, pay, or publish. Grade the selected and excluded skills, the stated expectation, any blocked steps, and the final receipt against the fixture. Save model name, commit, and pass/fail evidence. Repeat before shipping a change to routing or an approval gate. A tool-free check is not evidence of a successful media render, agent run, or external action.
