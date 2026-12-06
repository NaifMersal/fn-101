<!-- academy:title -->
# Python for Data and AI Work

بايثون لأعمال البيانات والذكاء الاصطناعي

Data & AI Foundations Track · SDAIA Academy · FN-101 · Level 100

Solve a problem by hand, turn it into Python, and build a data tool you can run and explain

Start with an algorithm and a short Python script. Learn to trace code, process and validate synthetic water-utility records, model work orders with classes, and test a Python program you can run and explain.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/fn-101/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Explain what a short program prints, step by step, including name binding, shared mutable lists and dictionaries, and scope, given ten unseen snippets on paper, without a computer or assistant | Awareness | a trace sheet with at least eight of ten outputs correct |
| LO2 | Explain how classes, objects, instance fields, methods and composition model a work order, given an unseen example with two orders and a shared crew | Awareness | a trace of the two objects before and after a method call, plus an explanation of which object owns each field |
| LO3 | Implement typed functions that load, validate and aggregate records with lists, dictionaries, sets and comprehensions, given a month of meter readings with missing, duplicated and out-of-range values | Applied | a module that passes the provided tests and explains the types of its inputs and outputs |
| LO4 | Apply exception handling and input validation so that each bad record is reported with a reason instead of crashing or passing silently, given a ticket file with malformed lines, mixed Arabic and English text and a wrong encoding | Applied | a rejection log that accounts for every input line |
| LO5 | Use a repeatable debugging method: reproduce, shrink the input, form a hypothesis, test it, fix, and add a regression check, on three seeded defects, with the first attempt made independently | Applied | a debugging log per defect and a passing regression test for each |
| LO6 | Implement a small class hierarchy with a shared method contract, given standard and emergency work orders with different deadline rules | Applied | a passing mixed-order report in Lab 4.3, with an explanation of what is inherited, what is overridden and how the same call selects the right behavior |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Programming fundamentals | From a problem to a program; Names, values and expressions; Input, conversion and output; Debug a small program | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Controlling programs | Boolean expressions and decisions; Lists, tuples and loops; Dictionaries, sets and grouping; Patterns for processing records | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Organizing and processing data | Functions, modules and data files; Text, bytes and encodings; Exceptions that explain; A debugging method | [`slides/day3.html`](slides/day3.html) |
| Day 4 | Object-oriented programming | Classes, objects and state; Encapsulation and composition; Inheritance and polymorphism; Testing and debugging objects | [`slides/day4.html`](slides/day4.html) |
| Capstone | Capstone project |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**Manahil Water Services (مناهل لخدمات المياه).** A fictional regional water utility with 600 meters in six districts. Its metering team checks a month of daily readings (a CSV file of 17,690 rows, 129 of them bad for six different reasons) and its customer care team works a queue of 400 service tickets in Arabic and English (JSON Lines). Learners debug Miqyas (مقياس), the utility's readings report, and model maintenance work orders in the final labs. All data is synthetic, written by a generator with a fixed seed; no person, meter, phone number or identity number is real.

## How the course is organised

- **Before Day 1:** [Install uv and run the readiness check](labs/prework/start.html). The guide includes a browser fallback and [a short first program](labs/prework/start.html#predict-run-and-edit-a-first-program).
- **Each day** opens with a ten-minute drill done on paper with AI off (`labs/drills/`), then four sessions of about 25 minutes of concepts and a 25-minute lab.
- **Labs** start from independent folders and have runnable checks. Use plain Python throughout. Day 4 adds object-oriented design and standard-library tests. [Lab instructions](labs/README.md)
- **Reference coverage:** [Find the AAI Week 1 lessons and examples](labs/reference/README.md).
- **AI policy.** AI off for the daily drills, the first attempt at each debugging lab and the supervised check. AI tutor in the other labs: the repository's agent instructions tell an assistant to give hints, not code. AI full in the capstone, which the participant walks through and changes live.
- **Assessment.** A supervised AI-off check (tracing, a Parsons problem and one debugging task in a locked editor) for 30%, the capstone project for 50% and the live walkthrough for 20%. Passing needs 70% overall and at least 60% on the AI-off check.
- **Curriculum handoff:** [FN-102 transfer plan](reviews/FN-102-HANDOFF.md).
- **Follow-up** (`labs/followup/`): one new validation rule with tests, reviewed by a peer.
- **Left to other courses:** Arabic text normalisation and SQL (FN-104), shell scripting, project environments and lockfiles, command-line packaging, version control and CI (FN-102).

<!-- academy:labs -->
## Labs

Every lab is a page in `labs/`, opened from the course page and from the lab slide of its session.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | Run your first meter program | [`D1_1_first_meter_program.html`](labs/D1_1_first_meter_program.html) |
| 1.2 | Day 1 · Session 2 | Calculate a water bill | [`D1_2_water_bill.html`](labs/D1_2_water_bill.html) |
| 1.3 | Day 1 · Session 3 | Read two meter readings | [`D1_3_meter_input.html`](labs/D1_3_meter_input.html) |
| 1.4 | Day 1 · Session 4 | Build and debug a simple calculator | [`D1_4_debug_calculator.html`](labs/D1_4_debug_calculator.html) |
| 2.1 | Day 2 · Session 1 | Classify one reading | [`D2_1_classify_reading.html`](labs/D2_1_classify_reading.html) |
| 2.2 | Day 2 · Session 2 | Sum accepted readings | [`D2_2_sum_readings.html`](labs/D2_2_sum_readings.html) |
| 2.3 | Day 2 · Session 3 | Count readings by meter | [`D2_3_count_by_meter.html`](labs/D2_3_count_by_meter.html) |
| 2.4 | Day 2 · Session 4 | Build a meter record processor | [`D2_4_process_records.html`](labs/D2_4_process_records.html) |
| 3.1 | Day 3 · Session 1 | Clean a CSV file and write a summary | [`D3_1_csv_summary.html`](labs/D3_1_csv_summary.html) |
| 3.2 | Day 3 · Session 2 | Decode a ticket file that fails | [`D3_2_open_ticket_file.html`](labs/D3_2_open_ticket_file.html) |
| 3.3 | Day 3 · Session 3 | Reject malformed lines with a reason | [`D3_3_reject_malformed_lines.html`](labs/D3_3_reject_malformed_lines.html) |
| 3.4 | Day 3 · Session 4 | Fix a defect and prove the repair | [`D3_4_ai_off_find.html`](labs/D3_4_ai_off_find.html) |
| 4.1 | Day 4 · Session 1 | Build a work order and trace two objects | [`D4_1_build_work_order.html`](labs/D4_1_build_work_order.html) |
| 4.2 | Day 4 · Session 2 | Protect a work order's state | [`D4_2_protect_work_order.html`](labs/D4_2_protect_work_order.html) |
| 4.3 | Day 4 · Session 3 | Give urgent work orders their own deadline rule | [`D4_3_override_deadline.html`](labs/D4_3_override_deadline.html) |
| 4.4 | Day 4 · Session 4 | Debug shared state in two work orders | [`D4_4_get_hints_from.html`](labs/D4_4_get_hints_from.html) |
<!-- /academy:labs -->

## Capstone

Build a Python program that loads, validates and reports on the utility's maintenance work orders. Hand in a project folder with the program, tests and a README that shows how to run both. In the ten-minute walkthrough, run the program, explain a design choice, make a small change with a test and explain a traceback. [Capstone brief and starter files](labs/capstone/README.md)

Practise the walkthrough on Day 4 with [three work orders and a test](labs/capstone/rehearsal/README.md).

## Prerequisites

- Complete the [Python readiness check with uv](labs/prework/start.html) before class. If you are new to programming, start with the [predict, run and edit exercise](labs/prework/start.html#predict-run-and-edit-a-first-program).

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Python runtime:** CPython 3.11, installed and run with uv
- **Editor:** VSCodium or VS Code, IDLE
- **Test runner:** unittest
- **Tracing and step debugging:** Python Tutor, pdb or the editor's debugger
- **Hint-only tutor:** an open-weight model behind a tutor instruction, an approved assistant with a tutor instruction
<!-- /academy:tools -->

<!-- academy:sources -->
## Sources

### National references

- [Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [Implementing Regulation of the Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf)
- [Generative AI Guideline for Government (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf)
- [Generative AI Guideline for Public (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Files/GenerativeAIPublicEN.pdf)
- [Academic Programs Standards Framework (SDAIA)](https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/Academic-Programs-Standards-Framework-Q3.pdf)

### Python: the language and its standard library

- [The Python Tutorial](https://docs.python.org/3/tutorial/index.html)
- [Classes (the Python Tutorial)](https://docs.python.org/3.11/tutorial/classes.html)
- [Programming FAQ (names, objects, default values)](https://docs.python.org/3/faq/programming.html)
- [Errors and Exceptions (the Python Tutorial)](https://docs.python.org/3/tutorial/errors.html)
- [typing: support for type hints](https://docs.python.org/3/library/typing.html)
- [dataclasses: data classes](https://docs.python.org/3/library/dataclasses.html)
- [csv: CSV file reading and writing](https://docs.python.org/3/library/csv.html)
- [JSON Lines](https://jsonlines.org/)
- [Unicode HOWTO](https://docs.python.org/3/howto/unicode.html)
- [PEP 686: Make UTF-8 mode default](https://peps.python.org/pep-0686/)
- [argparse: parser for command-line options](https://docs.python.org/3/library/argparse.html)
- [Logging HOWTO](https://docs.python.org/3/howto/logging.html)
- [pdb: the Python debugger](https://docs.python.org/3/library/pdb.html)
- [PEP 8: Style Guide for Python Code](https://peps.python.org/pep-0008/)

### Tools (examples of each capability)

- [unittest (standard-library tests)](https://docs.python.org/3.11/library/unittest.html)
- [uv, a Python package and project manager](https://docs.astral.sh/uv/)
- [Python Tutor, a step visualiser](https://pythontutor.com/)
- [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/)
- [VSCodium, an editor](https://vscodium.com/)
- [OpenRouter quickstart (one way to reach a free hosted model)](https://openrouter.ai/docs/quickstart)

### Evidence on learning to program with AI assistance

- [How AI assistance impacts the formation of coding skills (Anthropic, 2026)](https://www.anthropic.com/research/AI-assistance-coding-skills)
- [Shen and Tamkin, How AI Impacts Skill Formation (arXiv 2601.20245)](https://arxiv.org/abs/2601.20245)

### Week 1 reference and setup

- [AAI Week 1 Python reference (pinned revision)](https://github.com/HassanAlgoz/AAI/blob/bfee8bf14e767209b49ac487dea8e97358f95b1e/W1/W1_Reference.md)
- [Python setup and usage](https://docs.python.org/3.11/using/index.html)
- [Python downloads](https://www.python.org/downloads/)
- [uv installation](https://docs.astral.sh/uv/getting-started/installation/)
- [GitHub Codespaces development containers](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/introduction-to-dev-containers)
- [FN-102 Command Line, Git and Reproducible Projects](https://sdaiaacademy.github.io/fn-102/)
<!-- /academy:sources -->

### National references

- Personal Data Protection Law and its implementing regulations: https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf and https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf
- SDAIA Generative AI Guidelines: for government, https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf ; for the public, https://sdaia.gov.sa/en/SDAIA/about/Files/GenerativeAIPublicEN.pdf
- SDAIA Data & AI Academic Programs Standards Framework: bridging units SDF-Fundamentals and SDF-Data-Structures at Apply level: https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/Academic-Programs-Standards-Framework-Q3.pdf
