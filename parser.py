import pandas as pd

def parse_log(path):
    df = pd.read_csv(path, names=["time", "ip", "user", "status"], skipinitialspace=True)
    df["time"] = pd.to_datetime(df["time"], format="%Y-%m-%d %H:%M:%S", errors="coerce")
    df["status"] = df["status"].str.strip().str.upper()
    # kharab lines hata do
    df = df.dropna()
    df = df[df["status"].isin(["SUCCESS", "FAILED"])]
    return df.sort_values("time").reset_index(drop=True)

if __name__ == "__main__":
    logs = parse_log("sample_log.csv")
    print(logs.head())
    print("\nTotal:", len(logs))
    print("\nFailed attempts per IP:")
    print(logs[logs["status"] == "FAILED"]["ip"].value_counts().head())
