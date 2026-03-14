# 10_validation_checklist.md

# Template — Validation Checklist

## Purpose

This checklist is used to validate that a generated project or file is ready for local use, testing, and iteration.

It helps confirm that:
- the code matches the project plan
- files are in the correct locations
- imports work correctly
- tests exist and run
- the implementation follows the architecture
- the project is ready for the next loop of improvement

Use this checklist after:
- generating one or more files
- generating tests
- fixing bugs
- refactoring code
- before considering a module or project complete

---

# Validation Checklist

## 1. Project Structure Validation

- [ ] All required files from the File Manifest exist.
- [ ] No unexpected files were created.
- [ ] File names match the manifest exactly.
- [ ] Folder structure matches the Architecture document.
- [ ] Test files are placed in the correct `tests/` location.

---

## 2. Import Validation

- [ ] Each Python file imports successfully.
- [ ] There are no missing internal imports.
- [ ] There are no missing external dependencies.
- [ ] There are no circular import issues.
- [ ] Import paths match the intended module structure.

---

## 3. Responsibility Validation

- [ ] Each file only contains its intended responsibilities.
- [ ] Business logic is placed in the correct modules.
- [ ] Shared models are separated from services.
- [ ] Utility functions are not mixed with orchestration logic.
- [ ] The main entry point coordinates work rather than containing core logic.

---

## 4. Functional Validation

- [ ] The file or module performs the expected task.
- [ ] Valid inputs produce expected outputs.
- [ ] Invalid inputs are handled correctly.
- [ ] Edge cases have been considered.
- [ ] Output format matches requirements.

---

## 5. Error Handling Validation

- [ ] Important inputs are validated.
- [ ] Exceptions are meaningful and useful.
- [ ] Silent failures are avoided.
- [ ] Errors do not break unrelated parts of the project.
- [ ] Failure cases are clear enough to debug.

---

## 6. Code Quality Validation

- [ ] Code is readable and reasonably modular.
- [ ] Function and class names are clear.
- [ ] Unnecessary duplication has been reduced.
- [ ] The file is not overly complex for its purpose.
- [ ] The code is consistent with project conventions.

---

## 7. Test Validation

- [ ] Tests exist for important functions or classes.
- [ ] Tests cover normal behavior.
- [ ] Tests cover edge cases.
- [ ] Tests cover at least key failure cases.
- [ ] Tests can be run locally with `pytest`.

---

## 8. Runtime Validation

- [ ] The project runs without immediate syntax errors.
- [ ] The target file can be imported without crashing.
- [ ] The main workflow executes as expected.
- [ ] Sample inputs can be processed successfully.
- [ ] Logs or error messages are understandable.

---

## 9. Refactor Readiness Check

- [ ] The code works before refactoring begins.
- [ ] Tests pass before refactoring begins.
- [ ] Behavior is understood well enough to preserve it.
- [ ] The file is stable enough for cleanup and improvement.

---

## 10. Completion Check

A file or project can be considered complete for this iteration if:

- [ ] It matches the Project Brief, Requirements, Architecture, and File Manifest.
- [ ] It runs locally.
- [ ] It has passed relevant tests.
- [ ] Major bugs are resolved.
- [ ] It is ready for the next module, next feature, or portfolio presentation.

---

## 11. Notes

Use this section to record anything still incomplete, uncertain, or deferred.

- Pending item 1:
- Pending item 2:
- Deferred improvement:
- Known limitation:
