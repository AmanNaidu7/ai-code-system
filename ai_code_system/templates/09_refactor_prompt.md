# 09_refactor_prompt.md

# Template — Refactor Prompt

## Purpose

This prompt template is used to improve an existing file after it is already working.

The goal is to help the model:
- improve readability
- simplify structure
- reduce duplication
- strengthen modularity
- preserve behavior
- avoid breaking working functionality

This template should be used only after:
- the file runs successfully
- tests pass, or the current behavior is confirmed correct

---

# Refactor Prompt

## 1. Project Context

Project Title:
[Insert project title]

Project Summary:
[Short description from the Project Brief]

Related Documents:
- Project Brief
- Requirements
- Architecture
- File Manifest

---

## 2. Target File To Refactor

File Path:
```
[path/to/file.py]
```

Purpose of the File:
[Describe what this file is responsible for]

---

## 3. Current Code

Paste the current full code below.

```python
[paste current file contents here]
```

---

## 4. Refactor Goals

Refactor the file to improve the following areas:

- readability
- maintainability
- modularity
- naming clarity
- separation of concerns
- reduction of repeated logic
- type hints where appropriate
- docstrings where appropriate

Only include the goals that matter for this file.

---

## 5. Constraints

The refactor must follow these constraints:

- Preserve the existing behavior.
- Do not change the public interface unless explicitly requested.
- Do not rename the file.
- Do not change architecture unless explicitly requested.
- Do not add unnecessary abstraction.
- Do not rewrite unrelated logic.
- Keep the code practical and production-ready.

---

## 6. Validation Requirements

After refactoring, the file should:

- still satisfy its responsibilities in the File Manifest
- remain consistent with the Architecture
- import without errors
- preserve existing expected behavior
- continue passing relevant tests

---

## 7. Optional Improvement Areas

If useful, improve:

- input validation
- exception messages
- internal helper functions
- constant extraction
- logging clarity
- code comments

Do not over-engineer the file.

---

## 8. Output Rules

The model must:

- output only the full updated code for the target file
- do not include explanations
- do not include markdown formatting
- return a complete file, not a diff

---

## 9. Final Instruction

Refactor the target file to improve code quality while preserving behavior.

Make the code cleaner and easier to maintain, but do not change what it does.
