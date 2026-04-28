import csv
import os

def audit_csv(file_path):
    report = {}

    with open(file_path, newline='') as f:
        reader = list(csv.DictReader(f))

    total_rows = len(reader)
    report["total_rows"] = total_rows

    if total_rows == 0:
        return {"error": "Empty CSV file"}

    columns = reader[0].keys()

    # Missing values per column
    missing_counts = {}
    for col in columns:
        missing_counts[col] = sum(1 for row in reader if row[col] == "" or row[col] is None)
    report["missing_values"] = missing_counts

    # Duplicate rows
    row_tuples = [tuple(row.items()) for row in reader]
    duplicate_count = len(row_tuples) - len(set(row_tuples))
    report["duplicate_rows"] = duplicate_count

    # Unique values per column
    uniques = {}
    for col in columns:
        values = [row[col] for row in reader]
        uniques[col] = len(set(values))
    report["unique_values_per_column"] = uniques

    return report


if __name__ == "__main__":
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, "sample.csv")

    result = audit_csv(file_path)

    print("CSV AUDIT REPORT")
    print("----------------")
    for key, value in result.items():
        print(f"{key}: {value}")