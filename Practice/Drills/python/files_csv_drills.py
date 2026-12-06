"""FILES / CSV / EXCEPTIONS drills. Fill in each function (no input(), no printing: just do the job).
Run:  python3 check_files_csv.py            (checks THIS file)
Time target in brackets. Open T3 / Cheat Sheet E only AFTER you have tried."""
import csv
import os.path


# F1 [2 min] Write each string of `lines` on its own line. Old content must be REPLACED.
def write_lines(path, lines):
    with open(path, "w") as f:
        for line in lines:
            f.write(line + "\n")


# F2 [2 min] Add `text` as one new line at the END. Old content must stay.
def append_line(path, text):
    with open(path, "a") as f:
        f.write(text + "\n")


# F3 [4 min] File has one value per line. Return them as a list of floats.
#            Skip blank lines and lines that are not numbers (do not crash).
def read_numbers(path):
    numbers = []
    with open(path, "r") as f:
        for line in f:
            try:
                numbers.append(float(line.strip()))
            except ValueError:
                pass
    return numbers


# F4 [3 min] Create the CSV with the header row ONLY if the file is missing.
#            Return True if you created it, False if it already existed (never overwrite).
def setup_csv(path, header):
    if not os.path.exists(path):
        with open(path, "w", newline="") as f:
            csv.writer(f).writerow(header)
        return True
    return False


# F5 [2 min] Append one row [name, height] to the CSV.
def add_row(path, name, height):
    with open(path, "a", newline="") as f:
        csv.writer(f).writerow([name, height])


# F6 [3 min] Read the CSV (header Name,Height) and return a list of dicts:
#            [{"Name": "Amy", "Height": 165}, ...]  Height must be an int.
def read_rows(path):
    rows = []
    with open(path, "r", newline="") as f:
        for row in csv.DictReader(f):
            row["Height"] = int(row["Height"])
            rows.append(row)
    return rows


# F7 [5 min] Delete every row whose Name equals `name` (keep the header and the other rows).
#            Return how many rows were removed. (A CSV cannot be edited in place.)
def delete_name(path, name):
    with open(path, "r", newline="") as f:
        rows = list(csv.reader(f))
    header, data = rows[0], rows[1:]
    kept = [r for r in data if r[0] != name]
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(kept)
    return len(data) - len(kept)


# F8 [6 min] Using the csv module only (no pandas), return this text for a CSV with header Name,Height:
#            "Total records: 3\nAverage height: 172.5 cm\nMinimum height: 165 cm\nMaximum height: 182 cm\n"
#            (average with 1 decimal). If there are no records return "No records yet".
def summary_text(path):
    heights = [int(r["Height"]) for r in csv.DictReader(open(path, newline=""))]
    if not heights:
        return "No records yet"
    return (f"Total records: {len(heights)}\n"
            f"Average height: {sum(heights) / len(heights):.1f} cm\n"
            f"Minimum height: {min(heights)} cm\n"
            f"Maximum height: {max(heights)} cm\n")

# F9 [2 min] Convert text to int. Return `default` if it is not a whole number ("4.5", "abc", "").
def safe_int(text, default):
    try:
        return int(text)
    except ValueError:
        return default


# F10 [3 min] Return the whole text of the file. If it does not exist return
#             "File not found. Please try again."  (use try/except, not os.path).
def read_or_message(path):
    try:
        with open(path, "r") as f:
            return f.read()
    except FileNotFoundError:
        return "File not found. Please try again."
