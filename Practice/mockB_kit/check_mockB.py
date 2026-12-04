"""Auto-checker for Mock B.  Usage:  python3 check_mockB.py your_name_python_task.py
It copies your program and the starter CSV into a temp folder, runs it with the scripted input (stdin.txt),
runs it again typing only q, then checks the files, output and database. No solution is included."""
import sys, os, shutil, subprocess, tempfile, sqlite3, csv

if len(sys.argv) != 2: sys.exit(__doc__)
prog = os.path.abspath(sys.argv[1]); here = os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp()
shutil.copy(prog, os.path.join(tmp, "prog.py"))
shutil.copy(os.path.join(here, "module_scores.csv"), tmp)
stdin1 = open(os.path.join(here, "stdin.txt")).read()
env = dict(os.environ, MPLBACKEND="Agg")
def run(inp):
    return subprocess.run([sys.executable, "prog.py"], input=inp, text=True, capture_output=True, cwd=tmp, env=env, timeout=60)

score = 0; total = 0
def check(name, ok, marks):
    global score, total
    total += marks; score += marks if ok else 0
    print(("PASS " if ok else "FAIL ") + f"[{marks}] " + name)

r1 = run(stdin1)
if r1.returncode != 0:
    print("CRASH on run 1:\n", r1.stderr[-800:]); 
out1 = r1.stdout
csvp = os.path.join(tmp, "module_scores.csv")
rows = list(csv.reader(open(csvp))) if os.path.exists(csvp) else []
data = rows[1:]
# ---- Task 1
check("1a prints a message about the existing file", "exist" in out1.lower() or "append" in out1.lower(), 2)
check("1a header kept exactly once, file not overwritten", rows[:1] == [["Student","Module","Score","Hours"]] and len(rows) == 32, 2)
names = {(d[0], d[1]) for d in data[27:]}
check("1b four valid records appended with capital first letters",
      names == {("Mei","Physics"),("Dara","Maths"),("Kofi","Biology"),("Zoe","Chemistry")}, 3)
check("1b prints 'Data saved to module_scores.csv'", "Data saved to module_scores.csv" in out1, 1)
check("1b typing Q (capital) stops the loop (program finished)", r1.returncode == 0, 1)
check("1c rejects abc and 105 for score, -2 and x for hours", out1.lower().count("invalid") >= 4, 3)
check("1c rejects empty name", "empty" in out1.lower() or "cannot" in out1.lower(), 2)
# ---- Task 2
check("2a: 29 records after removing duplicates, 4 modules printed", "29" in out1 and "4" in out1, 3)
check("2b: mean 70.93, median 72.00, std 14.73, min 36, max 97 printed",
      all(x in out1 for x in ["70.93", "72.00", "14.73", "36", "97"]), 3)
sp = os.path.join(tmp, "score_summary.txt")
txt1 = open(sp).read() if os.path.exists(sp) else None
check("2c: score_summary.txt written with the results", txt1 is not None and "70.93" in txt1, 1)
# ---- Task 3
dbs = [f for f in os.listdir(tmp) if f.lower().startswith("scoresdb")]
check("3a: database file named ScoresDB created", len(dbs) > 0, 2)
n1 = None
if dbs:
    c = sqlite3.connect(os.path.join(tmp, dbs[0]))
    try:
        cols = [x[1].lower() for x in c.execute("PRAGMA table_info(Results)")]
        check("3a: table Results has Student, Module, Score, Hours", cols == ["student","module","score","hours"], 2)
        n1 = c.execute("SELECT COUNT(*) FROM Results").fetchone()[0]
        check("3b: 29 rows inserted (duplicates removed)", n1 == 29, 4)
    except Exception as e:
        check(f"3 table problem: {e}", False, 6)
    c.close()
o = out1
check("3c1: 'Records in Results' shows 29", "29" in o.split("Records in Results")[-1][:20] if "Records in Results" in o else False, 2)
check("3c2: module averages, highest first (Chemistry 85.25 first, Physics 61.50 last)",
      all(x in o for x in ["85.25","70.38","64.00","61.50"]) and o.find("85.25") < o.find("70.38") < o.find("64.00") < o.find("61.50"), 2)
check("3c3: top 3 are Zoe 97, Lena 95, Lena 90 in that order",
      all(x in o for x in ["Zoe","Lena"]) and o.find("97") < o.find("95", o.find("97")), 2)
# ---- re-run safety
r2 = run("q\n")
txt2 = open(sp).read() if os.path.exists(sp) else None
check("2c: summary file does not grow on re-run", txt1 is not None and txt1 == txt2, 1)
if dbs:
    c = sqlite3.connect(os.path.join(tmp, dbs[0]))
    n2 = c.execute("SELECT COUNT(*) FROM Results").fetchone()[0]; c.close()
    check("3b: re-running adds no duplicates (still 29 rows)", n2 == 29, 0)
    print("   (3b duplicate-proofing: " + ("OK" if n2 == 29 else f"BROKEN, now {n2} rows") + ")")
check("run 2 (only q) did not crash", r2.returncode == 0, 0)
print(f"\nAutomatic score: {score}/{total}.  Not auto-marked: histogram + bar chart figure (2d, 4 marks), naming/comments/style (see paper). Also open your figure once by hand.")
shutil.rmtree(tmp, ignore_errors=True)
