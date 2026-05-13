from flask import Flask
import psutil, datetime, platform

app = Flask(__name__)

HOURLY_RATE = 0.0201  # Standard_B2ls_v2 Canada Central (USD/hr)

@app.route('/')
def index():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    uptime = datetime.datetime.now() - datetime.datetime.fromtimestamp(psutil.boot_time())
    hours = uptime.total_seconds() / 3600
    h = int(hours)
    m = int((hours - h) * 60)
    cost_so_far = round(hours * HOURLY_RATE, 4)
    cost_month = round(HOURLY_RATE * 24 * 30, 2)
    cost_day = round(HOURLY_RATE * 24, 3)

    bar = lambda p: f'<div style="background:#111;border-radius:4px;overflow:hidden;margin:8px 0"><div style="background:#00ff41;width:{p}%;height:12px;border-radius:4px"></div></div><small>{p}%</small>'

    return f'''<!DOCTYPE html><html><head><meta charset="UTF-8"><title>Azure VM Stats</title>
    <meta http-equiv="refresh" content="5">
    <style>
        *{{margin:0;padding:0;box-sizing:border-box}}
        body{{background:#0a0a0a;color:#eee;font-family:monospace;padding:40px}}
        h1{{color:#00ff41;font-size:2rem;margin-bottom:4px;text-shadow:0 0 15px #00ff41}}
        .sub{{color:#666;margin-bottom:30px;font-size:.85rem}}
        .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}}
        .card{{background:#111;border:1px solid #222;border-radius:8px;padding:20px}}
        .card h3{{color:#00ff41;margin-bottom:12px;font-size:.9rem;text-transform:uppercase;letter-spacing:1px}}
        .val{{font-size:2rem;font-weight:bold;color:#fff}}
        .label{{color:#555;font-size:.8rem;margin-top:4px}}
        .cost-card{{background:#111;border:1px solid #00ff4133;border-radius:8px;padding:20px}}
        .cost-card h3{{color:#00ff41;margin-bottom:12px;font-size:.9rem;text-transform:uppercase;letter-spacing:1px}}
        .cost-val{{font-size:2rem;font-weight:bold;color:#00ff41}}
        .dot{{display:inline-block;width:8px;height:8px;background:#00ff41;border-radius:50%;margin-right:6px;animation:pulse 2s infinite}}
        @keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.3}}}}
        .footer{{margin-top:30px;color:#333;font-size:.75rem}}
        .row{{display:flex;justify-content:space-between;margin:6px 0;font-size:.85rem}}
        .row span:last-child{{color:#00ff41}}
    </style></head><body>
    <h1>&#9881; SERVER STATS</h1>
    <div class="sub"><span class="dot"></span>Live &mdash; refreshes every 5 seconds &mdash; Azure VM &mdash; Canada Central</div>
    <div class="grid">
        <div class="card"><h3>CPU Usage</h3><div class="val">{cpu}%</div>{bar(cpu)}<div class="label">Percentage CPU</div></div>
        <div class="card"><h3>Memory</h3><div class="val">{ram.percent}%</div>{bar(ram.percent)}<div class="label">{round(ram.used/1e9,1)} GB / {round(ram.total/1e9,1)} GB</div></div>
        <div class="card"><h3>Disk</h3><div class="val">{disk.percent}%</div>{bar(disk.percent)}<div class="label">{round(disk.used/1e9,1)} GB / {round(disk.total/1e9,1)} GB</div></div>
        <div class="card"><h3>Uptime</h3><div class="val">{h}h {m}m</div><div class="label" style="margin-top:8px">Since last boot</div></div>
        <div class="cost-card"><h3>&#128178; Azure Cost</h3>
            <div class="cost-val">${cost_so_far}</div>
            <div class="label">spent this session</div>
            <div style="margin-top:12px">
                <div class="row"><span>Per hour</span><span>${HOURLY_RATE}</span></div>
                <div class="row"><span>Per day</span><span>${cost_day}</span></div>
                <div class="row"><span>Per month</span><span>${cost_month}</span></div>
                <div class="row"><span>Budget left (~)</span><span>$200.00</span></div>
            </div>
        </div>
        <div class="card"><h3>VM Info</h3><div class="label" style="line-height:2">OS: Ubuntu 22.04 LTS<br>Size: Standard_B2ls_v2<br>Region: Canada Central<br>IP: 20.63.82.177</div></div>
    </div>
    <div class="footer">Auto-refreshing &bull; Built on Azure IaaS &bull; AZ-900 Learning Project</div>
    </body></html>'''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
