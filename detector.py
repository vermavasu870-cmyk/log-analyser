import pandas as pd
from parser import parse_log

WINDOW = pd.Timedelta(minutes=5)

def detect(logs):
    alerts = []

    def alert(row, kind, risk):
        alerts.append({"time": row["time"], "ip": row["ip"], "type": kind, "risk": risk})

    for ip, group in logs.groupby("ip"):
        fails, seen = [], set()
        for _, row in group.iterrows():
            # sirf pichhle 5 minute ke failed attempts rakho
            fails = [f for f in fails if row["time"] - f["time"] <= WINDOW]
            found = []
            if row["status"] == "FAILED":
                fails.append(row)
                if len(fails) >= 5:
                    found.append(("Brute force", "Medium"))
                if len({f["user"] for f in fails}) >= 5:
                    found.append(("Username guessing", "High"))
            else:
                if len(fails) >= 5:
                    found.append(("Account compromise", "High"))
                if row["time"].hour < 5:
                    found.append(("Odd time login", "Low"))
            # ek IP ke liye ek type ka alert ek hi baar
            for kind, risk in found:
                if kind not in seen:
                    seen.add(kind)
                    alert(row, kind, risk)

    return pd.DataFrame(alerts, columns=["time", "ip", "type", "risk"])

if __name__ == "__main__":
    print(detect(parse_log("sample_log.csv")).to_string(index=False))
