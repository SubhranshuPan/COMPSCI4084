import os
import csv
import matplotlib.pyplot as plt 
import numpy as np
import pandas as pd
import sqlite3
 

CSV_FILE = "module_scores.csv"
SUMMARY_FILE = "score_summary.txt"
DB_FILE = "ScoresDB"

def setup_csv(filename):
    print("Task 1 : CSV File Setup")
    if not os.path.exists(filename):
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Student", "Module", "Score", "Hours"])
            print(f"{filename} was created.")
    else:
        print(f"{filename} already exists and is open for appending")


def get_valid_number(prompt, convert, is_valid, error_msg):
    while True:
        try:
            value = convert(input(prompt))
            if is_valid(value):
                return value
        except ValueError:
            pass
        print(error_msg)

def enter_data(filename):
    with open(filename, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        while True:
            student = input("Enter student name (or 'q' to quit): ").strip()
            if student.lower() == "q":
                break
            if not student:
                print("This cannot be empty.")
                continue
            student = student.capitalize()

            while True:
                module = input("Enter module: ").strip()
                if module:
                    module = module.capitalize()
                    break
                print("This cannot be empty.")

            score = get_valid_number(
                "Enter score (0-100): ", int, lambda s: 0 <= s <= 100, "invalid Score - please enter whole number from 0 to 100."
            )

            hours = get_valid_number(
                "Enter study hours: ",
                float,
                lambda h: h > 0,
                "Invalid hours - please enter a positive number."
            )

            writer.writerow([student, module, score, hours])
            print(f"Record saved: {student}, {module}, {score}, {hours}")

    print(f"\nData saved to {filename}")

def analyse_scores(csv_filename, summary_filename):
    print("Task 2 : Summary Statistics")
    df = pd.read_csv(csv_filename).drop_duplicates()

    record_count = len(df)
    module_count = df["Module"].nunique()
    print(f"Remaning records: {record_count}")
    print(f"Different modules: {module_count}")

    if df.empty:
        print("no records to summarise")
        return df

    scores = df["Score"].to_numpy()
    mean_score = np.mean(scores)
    median_score = np.median(scores)
    std_score = np.std(scores)
    min_score = int(np.min(scores))
    max_score = int(np.max(scores))

    summary_lines = [
        f"Total records: {record_count}",
        f"Different modules: {module_count}",
        f"Mean Score: {mean_score:.2f}",
        f"Median Score: {median_score:.2f}",
        f"Population Standard deviation: {std_score:.2f}",
        f"Minimum Score: {min_score}",
        f"Maximum Score: {max_score}",
    ]

    for line in summary_lines[2:]:
        print(line)

    with open(summary_filename, "w", encoding="utf-8") as f:
        f.write("\n".join(summary_lines) + "\n")

    return df

def plot_scores(df):
    if df.empty:
        return

    module_means = df.groupby("Module")["Score"].mean()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))

    ax1.hist(df["Score"], bins=10, edgecolor="black")
    ax1.set_title("Score Distribution")
    ax1.set_xlabel("Score")
    ax1.set_ylabel("Frequency")

    ax2.bar(module_means.index, module_means.values)
    ax2.set_title("Mean score per module")
    ax2.set_xlabel("Module")
    ax2.set_ylabel("Mean score")

    plt.tight_layout()
    plt.show()


def save_and_query_db(df, db_name):
    print("Task3 : SQLite Database")
    conn = sqlite3.connect(db_name)
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS Results (
            Student TEXT NOT NULL,
            Module TEXT NOT NULL,
            Score INTEGER NOT NULL,
            Hours REAL NOT NULL,
            UNIQUE (Student, Module, Score, Hours)
        )
        """
    )

    rows = [
        (str(r.Student), str(r.Module), int(r.Score), float(r.Hours))
        for r in df.itertuples(index=False)
    ]
    cur.executemany(
        """
        INSERT OR IGNORE INTO Results (Student, Module, Score, Hours)
        VALUES (?, ?, ?, ?)
        """,
        rows,
    )
    conn.commit()

    cur.execute("SELECT COUNT(*) FROM Results")
    total_records = cur.fetchone()[0]
    print(f"Records in Results: {total_records}")

    cur.execute(
        """
        SELECT Module, AVG(Score)
        FROM Results
        GROUP BY Module
        ORDER BY AVG(Score) DESC
        """
    )
    print("Average score per module:")
    for module, avg_score in cur.fetchall():
        print(f" {module} {avg_score:.2f}")

    cur.execute(
        """
        SELECT Student, Module, Score
        FROM Results
        ORDER BY Score DESC
        LIMIT 3
        """
    )
    print("Top 3 Scores:")
    for student, module, score in cur.fetchall():
        print(f" {student} {module} {score}")


    conn.close()

def main():
    setup_csv(CSV_FILE)
    enter_data(CSV_FILE)
    df = analyse_scores(CSV_FILE, SUMMARY_FILE)
    plot_scores(df)
    save_and_query_db(df, DB_FILE)

if __name__ == "__main__":
    main()

