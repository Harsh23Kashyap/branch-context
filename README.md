# Branch Context

An independent teaching companion to Nick Merlino's reverse-engineering curriculum. Open a saved abstract branch program, select an input and node, compare interval and exact-set memberships, replay its concrete path and export a complete case or relation audit.

Across 728 frozen eight-node programs and all 23,296 concrete input paths, interval hulls admitted 67,104 false input/node pairs. Exact bitsets removed them, improving 724 programs and tying 4. Concrete enumeration is also exact and affordable here. These are finite synthetic memberships, not security detection rates, binary-analysis benchmarks, research novelty or measured student learning.

The language has an immutable five-bit input, conditional tests and two terminal labels. There is no real instruction decoding, executable loading, exploit, networking or model inference. The source syllabus contains no research algorithm or evaluated experiment. This project is separately authored and does not complete a course assignment or capstone; no endorsement, enrollment or advising opening is implied.

Website destination: https://harsh23kashyap.github.io/branch-context/ . Publication and hosted verification are separately recorded after the exact release passes. Official source: https://infosec.cs.umass.edu/564cybereffects . The linked Spring 2026 syllabus, revised 18 November 2025, was read to EOF along with all nine page renders. The course page lists 2027, while the linked PDF is explicitly 2026. Source acquisitions remain private; no PDF or assignment solution is redistributed.

The prospective protocol/input seal is 9a2a4228562948ed275aadebc4587095f91992e5, before implementation or scoring. All 729 scientific files matched a clean local rerun. A separately written checker uses ordinary sets and arithmetic-bit predicates, without importing the producer. It checked every program, all concrete paths, seven analytic fixtures, 12 invalid inputs and eight planted corruptions. Shared Python and language assumptions remain limitations.

Use Python 3.12 or newer and Node.js for syntax verification. No additional packages or GPU are needed:

```sh
python3 study/run.py --out analysis/reproduced
python3 study/check.py analysis/reproduced
python3 study/controls.py
python3 tools/build.py
python3 tools/verify.py
python3 -m http.server 8000 --directory site
```

Open http://localhost:8000 . A fresh calculation goes to its named output directory; the build copies the retained original results. Work counts remain in separate primitive units, never summed into a speedup. See FINDINGS.md, SOURCE_LEDGER.md, PROTOCOL.md and QA.md for exact scope. Personal contact notes, account history and private QA execution logs are excluded. No email, course message, issue or PR has been sent.
