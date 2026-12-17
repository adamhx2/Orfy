import csv
import os


def read_csv(file_path):

    try:
        with open(file_path, "r", encoding="utf-8", newline="") as file:
            reader = csv.reader(file)
            header = next(reader, None)
            rows = list(reader)

        if header is None:
            return [], []

        return header, rows

    except FileNotFoundError:
        return [], []


def write_csv(file_path, header, rows):

    dir_name = os.path.dirname(file_path)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)

    with open(file_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)

        if header:
            writer.writerow(list(header))

        writer.writerows(rows or [])


header, rows = read_csv("example.csv")

print("\n--- ORFY DATA PROFILER ---")
print("Records:", len(rows))
print("Columns:", len(header))

for index, column in enumerate(header):
    values = [row[index] for row in rows if index < len(row)]
    missing = sum(1 for value in values if not value.strip())
    unique = len(set(values))

    print(f"\n{column}")
    print(f"  Missing values: {missing}")
    print(f"  Unique values:  {unique}")
    if values and missing == 0 and unique == len(rows):
        print("  Potential primary key: Yes")
duplicates = len(rows) - len(set(tuple(row) for row in rows))

print("\n--- DATA QUALITY SUMMARY ---")
print("Duplicate records:", duplicates)
