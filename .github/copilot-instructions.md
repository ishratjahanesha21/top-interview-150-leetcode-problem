# Copilot Instructions — Top_interviwe_150

Purpose
- Help AI coding agents be productive in this small LeetCode solutions repo.

Big picture
- This repository contains standalone Python solution scripts (single-file problems). Each file typically defines one function matching the LeetCode signature and an example usage / ad-hoc runner at the bottom.
- Example: the merging algorithm is implemented in [margesortarray.py](margesortarray.py#L1-L100) as `merge(nums1, m, nums2, n)` which mutates `nums1` in-place using reverse pointers.

Key files & components
- [margesortarray.py](margesortarray.py#L1-L100): canonical example — small, self-contained algorithm + example run.

Project-specific conventions
- Single-file solutions: expect one function per file with a small runner at the bottom that demonstrates usage. Do not add heavy scaffolding inside existing solution files.
- Keep LeetCode-compatible signatures and semantics (e.g., `merge(nums1, m, nums2, n)` must mutate `nums1` in-place). Avoid changing the function contract unless the task explicitly asks for a refactor.
- Minimal dependencies: projects are pure-Python scripts without external packages.

Developer workflows (how to run, debug, test)
- Run a file locally to verify behavior: `python3 margesortarray.py`.
- Debugging: use small print statements or run the function in an interactive REPL. For more structured debugging, run the script under a debugger (e.g., VS Code Run/Debug) since there is no test harness yet.
- Add tests using `pytest` if you create a test suite. Example suggested test file: `tests/test_margesortarray.py` that imports `merge` from `margesortarray.py` and exercises boundary cases.

Patterns for code changes
- When improving an existing solution file:
  - Preserve the original LeetCode signature and behavior by default.
  - If adding type hints or refactors, keep them non-breaking and add unit tests demonstrating equivalence.
  - Keep scripts compact; prefer creating new test files or helper modules for shared utilities.

Integration points & dependencies
- There are no external integrations in this repo. Expect Python 3.8+ runtime.

Suggested prompts for AI agents (examples)
- "Refactor `merge` in [margesortarray.py](margesortarray.py#L1-L100) to add type hints and unit tests with pytest, keeping the same in-place behavior." 
- "Add edge-case tests for `merge` including empty arrays and duplicates, create `tests/test_margesortarray.py` and a minimal `pytest` command in README." 

Commit & contribution notes
- Small focused commits. Suggested prefixes: `fix:`, `feat:`, `chore:`. Example: `test: add pytest cases for merge()`.

If anything here is unclear or you want additional coverage (CI, test harness, multiple problems), tell me which parts to expand and I will iterate.
