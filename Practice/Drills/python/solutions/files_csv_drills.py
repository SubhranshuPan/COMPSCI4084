"""Reference answers. Try the drills first."""
import csv
import os.path


def write_lines(path, lines):
    with open(path, "w") as f:                     # "w" replaces the old content
        for line in lines:
            f.write(line + "\n")                   # write() needs a str and your own \n


def append_line(path, text):
    with open(path, "a") as f:                     # "a" = after the last line
        f.write(text + "\n")


def read_numbers(path):
    numbers = []
    with open(path, "r") as f:
        for line in f:                             # one line at a time
            try:
                numbers.append(float(line.strip()))    # "" and "abc" raise ValueError
            except ValueError:
                pass                               # skip it, keep going
    return numbers


def setup_csv(path, header):
    if not os.path.exists(path):                   # peek in the drawer first
        with open(path, "w", newline="") as f:     # safe to use "w": nothing to destroy
            csv.writer(f).writerow(header)         # header ONCE
        return True
    return False                                   # exists: do not touch it


def add_row(path, name, height):
    with open(path, "a", newline="") as f:
        csv.writer(f).writerow([name, height])


def read_rows(path):
    rows = []
    with open(path, "r", newline="") as f:
        for row in csv.DictReader(f):              # row = {"Name": "Amy", "Height": "165"}
            row["Height"] = int(row["Height"])     # csv gives strings: convert
            rows.append(row)
    return rows


def delete_name(path, name):
    with open(path, "r", newline="") as f:         # 1. file -> list
        rows = list(csv.reader(f))
    header, data = rows[0], rows[1:]
    kept = [r for r in data if r[0] != name]       # 2. change the LIST
    with open(path, "w", newline="") as f:         # 3. list -> file (overwrite)
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(kept)
    return len(data) - len(kept)


def summary_text(path):
    heights = [int(r["Height"]) for r in csv.DictReader(open(path, newline=""))]
    if not heights:                                # header only: avoid divide by zero
        return "No records yet"
    return (f"Total records: {len(heights)}\n"
            f"Average height: {sum(heights) / len(heights):.1f} cm\n"
            f"Minimum height: {min(heights)} cm\n"
            f"Maximum height: {max(heights)} cm\n")


def safe_int(text, default):
    try:
        return int(text)
    except ValueError:
        return default


def read_or_message(path):
    try:
        with open(path, "r") as f:
            return f.read()
    except FileNotFoundError:
        return "File not found. Please try again."
