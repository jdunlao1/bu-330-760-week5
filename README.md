# Week 5: CSV Auditor Skill

## Overview
This project implements a reusable AI skill that audits CSV files for common data quality issues such as missing values, duplicate rows, and column uniqueness.

The skill combines model reasoning with deterministic Python code to ensure accurate and reliable results when working with structured data.

---

## Why this requires code
This task requires precise counting and validation over structured data. A language model alone cannot reliably detect duplicates or compute exact counts without executing code. The Python script performs the deterministic portion of the workflow.

---

## What the skill does
The CSV Auditor:
- counts total rows
- identifies missing values per column
- detects duplicate rows
- calculates unique values per column

---

## Project Structure

.agents/
  skills/
    csv-audit/
      SKILL.md
      scripts/
        audit.py
        sample.csv
README.md

---

## How to run

cd .agents/skills/csv-audit/scripts  
python3 audit.py

---

## Example Output

CSV AUDIT REPORT
----------------
total_rows: 4
missing_values: {'name': 0, 'age': 1, 'city': 0}
duplicate_rows: 1
unique_values_per_column: {'name': 3, 'age': 3, 'city': 3}

---

## Reflection

### What I did
I built a reusable CSV auditing skill that performs deterministic checks on structured data using Python.

### Decisions
I selected this problem because it requires exact computation and validation that cannot be handled reliably through prompting alone.

### Challenges
The main challenge was ensuring the script correctly reads file paths and processes CSV data consistently.

### What I learned
I learned how to design a reusable AI skill that separates reasoning from execution, and how to clearly define when code is necessary versus when prompting is sufficient.

---

## Demo Video
https://youtu.be/NRV68_j7m_I