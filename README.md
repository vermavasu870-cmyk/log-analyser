# Log Analyzer

A Flask web app that reads login logs, detects suspicious activity and shows the alerts on a dashboard.

## Detection rules

| Alert | Rule | Risk |
|---|---|---|
| Brute force | 5+ failed logins from one IP within 5 minutes | Medium |
| Username guessing | 5+ different usernames failed from one IP within 5 minutes | High |
| Account compromise | Successful login after 5+ recent failures | High |
| Odd time login | Successful login between 12 AM and 5 AM | Low |

## Tech stack

Python, Flask, Pandas, SQLite, Chart.js

## How to run

```
pip install flask pandas
python generate_logs.py
python app.py
```

Open http://127.0.0.1:5000 and upload `sample_log.csv`.

## Log format

```
2026-12-26 02:14:09, 192.168.1.45, admin, FAILED
```

The sample data is synthetic.

## Limitations

- Supports only the CSV format shown above.
- Rules are fixed thresholds, not machine learning.
