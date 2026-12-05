#!/usr/bin/env python3
import json
from pathlib import Path
import subprocess
import time
from urllib.request import urlopen

root = Path(__file__).resolve().parent
evidence = root / "evidence"
def run(*args):
    return subprocess.check_output(args, cwd=root, text=True, stderr=subprocess.STDOUT)

for attempt in range(60):
    try:
        with urlopen("http://localhost:8080/health/database", timeout=2) as response:
            data = json.load(response)
        assert data == {"database": "banking_db", "result": 1}, data
        break
    except Exception:
        if attempt == 59: raise
        time.sleep(1)
logs = run("docker", "compose", "logs", "--no-color", "banking-app")
assert "HikariPool-1 - Start completed." in logs
assert "Connected to database: banking_db" in logs
assert "Connection refused" not in logs
rows = [json.loads(line) for line in run("docker", "compose", "ps", "--format", "json").splitlines() if line]
assert {row["Service"] for row in rows} == {"core-db", "banking-app"}
assert all(row["State"] == "running" for row in rows)
assert next(row for row in rows if row["Service"] == "core-db")["Health"] == "healthy"
sql = run("docker", "compose", "exec", "-T", "core-db", "psql", "-U", "postgres", "-d", "banking_db", "-Atc", "SELECT current_database()")
assert sql.strip() == "banking_db"
(evidence / "startup.log").write_text(logs)
(evidence / "compose-ps.txt").write_text(run("docker", "compose", "ps"))
(evidence / "database-check.txt").write_text(sql)
(evidence / "verification.txt").write_text("PASS: both Compose services running; core-db healthy.\nPASS: HikariCP starts and connects to banking_db without Connection refused.\nPASS: HTTP SELECT 1 returns " + json.dumps(data) + "\nPASS: psql confirms banking_db.\n")
print((evidence / "verification.txt").read_text())
