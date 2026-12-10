# Dataset Group KFold Planner

**GOVIND AI LABS — Govind Singh Kushwah**

Assign fictional grouped records to deterministic cross-validation folds without splitting groups.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Greedy largest-group-first assignment balances record counts, not labels. Requires at least k groups. Reports fold assignments, not model accuracy.

## Research Context and Attribution

- [jijunhao/SyntheticResumeData](https://github.com/jijunhao/SyntheticResumeData) — register #60, reported license: Apache-2.0; research reference only.
- [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) — register #66, reported license: MIT; research reference only.
- [Trusted-AI/AIF360](https://github.com/Trusted-AI/AIF360) — register #67, reported license: Apache-2.0; research reference only.

Independently written with AI assistance. No upstream source, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

10 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
