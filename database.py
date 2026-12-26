import sqlite3
from parser import parse_log
from detector import detect

DB = "logs.db"

def save(logs, alerts):
    con = sqlite3.connect(DB)
    # time ko text bana kar save karo
    for name, df in (("logs", logs), ("alerts", alerts)):
        df.astype({"time": str}).to_sql(name, con, if_exists="replace", index=False)
    con.close()

def query(sql, params=()):
    con = sqlite3.connect(DB)
    rows = con.execute(sql, params).fetchall()
    con.close()
    return rows

if __name__ == "__main__":
    logs = parse_log("sample_log.csv")
    save(logs, detect(logs))
    print("Logs saved:", query("SELECT COUNT(*) FROM logs")[0][0])
    print("Alerts by risk:")
    for risk, count in query("SELECT risk, COUNT(*) FROM alerts GROUP BY risk"):
        print(" ", risk, count)
