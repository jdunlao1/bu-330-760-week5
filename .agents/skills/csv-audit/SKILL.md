---
name: csv-audit
description: Validates CSV files by detecting missing values, duplicate rows, and column uniqueness. Use when auditing structured tabular data for quality issues.
---

## When to use
Use this skill when working with structured CSV data and you need to:
- check for missing or incomplete values
- identify duplicate rows
- understand how unique each column is

## When NOT to use
Do not use this skill for:
- unstructured text data
- simple manual inspection tasks
- very large datasets where performance optimization is required

## Inputs
- file_path: path to a CSV file

## Output
A structured report containing:
- total_rows: number of rows in the dataset
- missing_values: count of missing values per column
- duplicate_rows: number of duplicate rows
- unique_values_per_column: count of unique values per column

## Steps
1. Load the CSV file using a dictionary-based reader
2. Count total rows
3. Check each column for missing values
4. Detect duplicate rows by comparing row tuples
5. Calculate unique values per column
6. Return a structured report

## Limitations
- Assumes a well-formatted CSV file with headers
- Does not handle malformed or corrupted files
- Not optimized for very large datasets