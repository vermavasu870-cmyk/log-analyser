from flask import Flask, Response, request, render_template_string
from parser import parse_log
from detector import detect
from database import save, query

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024  # 2 MB limit

PAGE = """
<!doctype html>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Log Analyzer</title>
<style>
body{font-family:sans-serif;max-width:800px;margin:auto;padding:16px}
table{width:100%;border-collapse:collapse}
td,th{border:1px solid #ccc;padding:6px;text-align:left}
.High{color:#c00;font-weight:bold}.Medium{color:#c60}.Low{color:#070}
</style>
<h1>Log Analyzer</h1>
<form method="post" enctype="multipart/form-data">
  <input type="file" name="log" accept=".csv" required>
  <button>Analyze</button>
</form>
<p>{{ message }}</p>
{% if alerts %}
<canvas id="chart"></canvas>
<p><a href="/report">Download CSV report</a></p>
<table>
<tr><th>Time</th><th>IP</th><th>Type</th><th>Risk</th></tr>
{% for time, ip, kind, risk in alerts %}
<tr><td>{{ time }}</td><td>{{ ip }}</td><td>{{ kind }}</td><td class="{{ risk }}">{{ risk }}</td></tr>
{% endfor %}
</table>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
<script>
new Chart(document.getElementById("chart"), {
  type: "bar",
  data: {labels: ["High", "Medium", "Low"],
         datasets: [{label: "Alerts", data: {{ counts|tojson }},
                     backgroundColor: ["#c00", "#c60", "#070"]}]},
  options: {scales: {y: {beginAtZero: true, ticks: {precision: 0}}}}
});
</script>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    message, alerts = "Log file upload karo.", []
    if request.method == "POST":
        try:
            logs = parse_log(request.files["log"])
            if logs.empty:
                raise ValueError
            save(logs, detect(logs))
            alerts = query("SELECT time, ip, type, risk FROM alerts ORDER BY time")
            message = f"{len(logs)} lines check hui, {len(alerts)} alerts mile."
        except Exception:
            message = "File ka format sahi nahi hai."
    counts = [sum(a[3] == r for a in alerts) for r in ("High", "Medium", "Low")]
    return render_template_string(PAGE, message=message, alerts=alerts, counts=counts)

@app.route("/report")
def report():
    rows = query("SELECT time, ip, type, risk FROM alerts ORDER BY time")
    text = "time,ip,type,risk\n" + "".join(",".join(r) + "\n" for r in rows)
    return Response(text, mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=report.csv"})

if __name__ == "__main__":
    app.run()
