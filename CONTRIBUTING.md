# Contributing to Project Xerxes

We welcome code, documentation, benchmarks, security review, hardware testing and research. Contributors do not need a GPU.

## Before you start
1. Read [ARCHITECTURE.md](ARCHITECTURE.md), [GOVERNANCE.md](GOVERNANCE.md), [SECURITY.md](SECURITY.md), and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
2. Search existing issues and discussions. Use **good first issue** for smaller tasks.
3. Open an issue before starting significant work. Major protocol or architecture changes require an RFC in `rfcs/`.
4. Never submit secrets, confidential prompts, unlicensed artifacts, personally identifying information or proprietary model weights.

## Local development

Python 3.11+ and Git required. A GPU is optional.

```bash
python -m venv .venv
# On Linux/macOS: source .venv/bin/activate
# On Windows: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
pytest
ruff check .
ruff format --check .
mypy src
```

## Workflow
1. Fork, then create a focused branch.
2. Make changes with tests and documentation.
3. Run checks, then open a pull request using the template.
4. Explain behavior, security implications, compatibility impact, and benchmark methodology.
5. Respond constructively to reviewer feedback. No one merges their own security-critical or governance changes without independent review when multiple maintainers exist.

Use meaningful commit subjects, preferably Conventional Commits (for example, `feat(node): report allocatable memory`).

## DCO and licensing
Contributions are supplied under Apache-2.0 unless specifically stated otherwise and approved. Sign every commit using `git commit -s` (Developer Certificate of Origin v1.1), certifying you have the right to contribute the work. Do not copy code, documents, datasets or models whose licenses are incompatible with the project.

## Benchmarks
All performance claims require baseline measurements and hardware, driver, runtime, model revision, quantization, batch size, sequence length, topology, network metrics, and test procedure. Report regressions as well as improvements.

## Discussions
Issues are for actionable work. Discussions are for broader questions and exploratory proposals. Report vulnerabilities privately as documented in SECURITY.md.