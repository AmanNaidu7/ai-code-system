# SOP.md

# Standard Operating Procedure --- AI Code Generation Workflow

## Purpose

This document defines the **standard workflow for building software
using the template system and a local LLM (e.g., Ollama)**.

The goal is to produce consistent, maintainable codebases by following a
structured process instead of ad‑hoc prompting.

This SOP ensures that: - architecture is defined before coding - files
are generated in a controlled order - tests validate behavior - bugs are
fixed iteratively - code quality improves over time

------------------------------------------------------------------------

# Overview of the Workflow

The development process follows this pipeline:

1.  Define the project
2.  Specify requirements
3.  Design architecture
4.  Define the file manifest
5.  Define generation order
6.  Generate files
7.  Generate tests
8.  Run tests and fix bugs
9.  Refactor code
10. Validate completion

Each stage corresponds to one of the templates in the `templates/`
folder.

------------------------------------------------------------------------

# Directory Structure

Example project layout:

    ai_code_system/
    │
    ├── templates/
    │   ├── 01_project_brief.md
    │   ├── 02_requirements.md
    │   ├── 03_architecture.md
    │   ├── 04_file_manifest.md
    │   ├── 05_generation_order.md
    │   ├── 06_file_build_prompt.md
    │   ├── 07_test_prompt.md
    │   ├── 08_bugfix_prompt.md
    │   ├── 09_refactor_prompt.md
    │   └── 10_validation_checklist.md
    │
    ├── examples/
    │   └── sample_project/
    │
    ├── SOP.md
    └── plan.txt

------------------------------------------------------------------------

# Stage 1 --- Define the Project

Template: `01_project_brief.md`

Steps:

1.  Describe the problem being solved.
2.  Define the system purpose.
3.  Identify inputs and outputs.
4.  Define scope and constraints.

Output: A clear project brief that anchors the entire system.

------------------------------------------------------------------------

# Stage 2 --- Define Requirements

Template: `02_requirements.md`

Steps:

1.  Write functional requirements.
2.  Define non‑functional requirements.
3.  Identify edge cases.
4.  Define acceptance criteria.

Output: A clear specification of what the system must do.

------------------------------------------------------------------------

# Stage 3 --- Design Architecture

Template: `03_architecture.md`

Steps:

1.  Choose architecture style.
2.  Define system components.
3.  Design folder structure.
4.  Define module responsibilities.
5.  Define dependency rules.

Output: A stable architecture blueprint.

------------------------------------------------------------------------

# Stage 4 --- Create File Manifest

Template: `04_file_manifest.md`

Steps:

1.  List every file in the project.
2.  Define the purpose of each file.
3.  Define classes and functions.
4.  Define dependencies between files.

Output: A deterministic list of files to generate.

------------------------------------------------------------------------

# Stage 5 --- Define Generation Order

Template: `05_generation_order.md`

Files should usually be generated in this order:

1.  Config files
2.  Models
3.  Utilities
4.  Services
5.  Interfaces
6.  Main entry point
7.  Tests

This avoids dependency errors.

------------------------------------------------------------------------

# Stage 6 --- Generate Source Files

Template: `06_file_build_prompt.md`

Process:

1.  Select the next file from the manifest.
2.  Fill the prompt template.
3.  Paste into Ollama.
4.  Save the generated file into VS Code.

Important rules:

-   Generate **one file at a time**
-   Do not allow the model to invent new files
-   Do not change architecture during generation

------------------------------------------------------------------------

# Stage 7 --- Generate Tests

Template: `07_test_prompt.md`

Steps:

1.  Generate pytest tests for the file.
2.  Save tests to the `tests/` folder.
3.  Ensure tests reflect requirements and edge cases.

Run tests using:

    pytest

------------------------------------------------------------------------

# Stage 8 --- Fix Bugs

Template: `08_bugfix_prompt.md`

Steps:

1.  Run code or tests.
2.  Capture the traceback or failing test.
3.  Paste it into the bugfix prompt.
4.  Generate a corrected file.
5.  Replace the old file and re‑test.

Important rule:

Fix **one bug at a time**.

------------------------------------------------------------------------

# Stage 9 --- Refactor Code

Template: `09_refactor_prompt.md`

Only refactor **after the code works**.

Refactoring goals:

-   improve readability
-   simplify logic
-   reduce duplication
-   add type hints or docstrings

Behavior must remain unchanged.

------------------------------------------------------------------------

# Stage 10 --- Validate Completion

Template: `10_validation_checklist.md`

Use this checklist to confirm:

-   structure matches architecture
-   files match the manifest
-   imports work
-   tests pass
-   behavior matches requirements

Only then consider the module complete.

------------------------------------------------------------------------

# Key Rules for Using LLMs

1.  Generate **one file at a time**.
2.  Never allow architecture changes mid‑build.
3.  Always use the File Manifest.
4.  Always generate tests.
5.  Fix errors before generating new files.

------------------------------------------------------------------------

# Recommended Iteration Loop

    generate file
          ↓
    generate tests
          ↓
    run tests
          ↓
    fix bugs
          ↓
    refactor
          ↓
    validate

Repeat until the system is complete.

------------------------------------------------------------------------

# Example Use Case

Typical workflow for a new project:

1.  Fill templates 01--05.
2.  Generate the first source file.
3.  Generate tests.
4.  Run tests.
5.  Fix bugs.
6.  Repeat for each file.

This creates a structured, reliable AI‑assisted development process.

------------------------------------------------------------------------

# Notes

This SOP should evolve over time as: - prompts improve - models
improve - new best practices are discovered.
