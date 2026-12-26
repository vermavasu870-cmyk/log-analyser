import random
from datetime import datetime, timedelta

random.seed(1)
start = datetime(2026, 12, 25, 9, 0, 0)
rows = []

def add(t, ip, user, status):
    rows.append((t, f"{t:%Y-%m-%d %H:%M:%S}, {ip}, {user}, {status}"))

# normal din ke logins
for i in range(60):
    t = start + timedelta(minutes=i * 8, seconds=random.randint(0, 59))
    status = "FAILED" if random.random() < 0.1 else "SUCCESS"
    add(t, f"192.168.1.{random.randint(10, 20)}", random.choice(["vasu", "amit", "neha"]), status)

# brute force, phir successful login (raat ko)
night = datetime(2026, 12, 26, 2, 14, 0)
for i in range(8):
    add(night + timedelta(seconds=i * 10), "45.33.12.9", "admin", "FAILED")
add(night + timedelta(seconds=90), "45.33.12.9", "admin", "SUCCESS")

# username guessing
for i, user in enumerate(["root", "test", "guest", "oracle", "user", "backup"]):
    add(night + timedelta(minutes=30, seconds=i * 15), "103.21.4.7", user, "FAILED")

with open("sample_log.csv", "w") as f:
    f.write("\n".join(line for _, line in sorted(rows)) + "\n")
print(len(rows), "lines bani: sample_log.csv")
