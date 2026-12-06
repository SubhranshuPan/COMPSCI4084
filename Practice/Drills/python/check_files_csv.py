"""Usage: python3 check_files_csv.py [solutions]"""
import importlib.util, os, sys, tempfile

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "solutions" if "solutions" in sys.argv[1:] else "", "files_csv_drills.py")
spec = importlib.util.spec_from_file_location("d", src); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)

passed = failed = 0
def check(name, fn):
    global passed, failed
    try:
        ok = bool(fn())
    except Exception as e:
        ok, name = False, f"{name}  (raised {type(e).__name__})"
    passed += ok; failed += not ok
    print(("PASS  " if ok else "FAIL  ") + name)

def text(p): return open(p).read()
def csvfile(p, body): open(p, "w", newline="").write(body)

with tempfile.TemporaryDirectory() as tmp:
    os.chdir(tmp)
    # F1
    open("a.txt", "w").write("OLD\n"); d.write_lines("a.txt", ["x", "y"])
    check("F1 writes lines, replaces old", lambda: text("a.txt") == "x\ny\n")
    # F2
    d.append_line("a.txt", "z")
    check("F2 appends, keeps old", lambda: text("a.txt") == "x\ny\nz\n")
    # F3
    open("n.txt", "w").write("1\n2.5\n\nabc\n4\n")
    check("F3 numbers, skips bad/blank", lambda: d.read_numbers("n.txt") == [1.0, 2.5, 4.0])
    # F4
    check("F4 creates when missing", lambda: d.setup_csv("h.csv", ["Name", "Height"]) is True and text("h.csv").strip() == "Name,Height")
    open("h.csv", "a").write("Amy,165\n")
    check("F4 returns False, no overwrite", lambda: d.setup_csv("h.csv", ["Name", "Height"]) is False and "Amy,165" in text("h.csv"))
    # F5
    d.add_row("h.csv", "Ben", 172)
    check("F5 appended row", lambda: text("h.csv").splitlines() == ["Name,Height", "Amy,165", "Ben,172"])
    check("F5 no blank lines between rows", lambda: "\n\n" not in text("h.csv") and "\r\r" not in text("h.csv"))
    # F6
    check("F6 dicts with int heights", lambda: d.read_rows("h.csv") == [{"Name": "Amy", "Height": 165}, {"Name": "Ben", "Height": 172}])
    # F7
    csvfile("p.csv", "Name,Height\nAmy,165\nBen,172\nAmy,170\n")
    check("F7 returns number removed", lambda: d.delete_name("p.csv", "Amy") == 2)
    check("F7 keeps header and others", lambda: text("p.csv").splitlines() == ["Name,Height", "Ben,172"])
    check("F7 missing name removes 0", lambda: d.delete_name("p.csv", "Zed") == 0 and "Ben,172" in text("p.csv"))
    # F8
    csvfile("s.csv", "Name,Height\nAmy,165\nBen,172\nGus,182\n")
    check("F8 summary text", lambda: d.summary_text("s.csv") == "Total records: 3\nAverage height: 173.0 cm\nMinimum height: 165 cm\nMaximum height: 182 cm\n")
    csvfile("e.csv", "Name,Height\n")
    check("F8 header only", lambda: d.summary_text("e.csv") == "No records yet")
    # F9
    check("F9 safe_int", lambda: d.safe_int("12", 0) == 12 and d.safe_int("4.5", -1) == -1 and d.safe_int("", -1) == -1 and d.safe_int("abc", 9) == 9)
    # F10
    open("r.txt", "w").write("hello")
    check("F10 reads existing", lambda: d.read_or_message("r.txt") == "hello")
    check("F10 missing -> message", lambda: d.read_or_message("nope.txt") == "File not found. Please try again.")
    os.chdir(here)
print(f"\n{passed} passed, {failed} failed")
