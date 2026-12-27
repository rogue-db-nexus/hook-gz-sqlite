import csv, gzip, json, signal, sqlite3, sys
signal.signal(signal.SIGPIPE, signal.SIG_DFL)
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE hooks(ts TEXT, name TEXT)")
with gzip.open(sys.argv[1], "rt", encoding="utf-8") as fh:
    rows = [(r[0], r[1]) for r in csv.reader(fh) if len(r) >= 2]
conn.executemany("INSERT INTO hooks VALUES (?,?)", rows)
n = conn.execute("SELECT COUNT(*) FROM hooks").fetchone()[0]
print(json.dumps({"imported": n}, separators=(",", ":")))