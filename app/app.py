from flask import Flask, request, redirect, url_for
from azure.storage.blob import BlobServiceClient
import psutil, datetime, os

app = Flask(__name__)

HOURLY_RATE = 0.0201  # Standard_B2ls_v2 Canada Central (USD/hr)
STORAGE_CONN = os.environ.get("AZURE_STORAGE_CONNECTION_STRING", "")
CONTAINER    = "uploads"

def get_blob_client():
    return BlobServiceClient.from_connection_string(STORAGE_CONN)

def list_blobs():
    try:
        client = get_blob_client()
        container = client.get_container_client(CONTAINER)
        return [b.name for b in container.list_blobs()]
    except Exception as e:
        return [f"Error: {e}"]

def bar(p):
    return (f'<div style="background:#111;border-radius:4px;overflow:hidden;margin:8px 0">'
            f'<div style="background:#00ff41;width:{p}%;height:12px;border-radius:4px"></div></div>'
            f'<small>{p}%</small>')

@app.route('/')
def index():
    cpu  = psutil.cpu_percent(interval=1)
    ram  = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    uptime = datetime.datetime.now() - datetime.datetime.fromtimestamp(psutil.boot_time())
    hours = uptime.total_seconds() / 3600
    h = int(hours)
    m = int((hours - h) * 60)
    cost_so_far = round(hours * HOURLY_RATE, 4)
    cost_month  = round(HOURLY_RATE * 24 * 30, 2)
    cost_day    = round(HOURLY_RATE * 24, 3)

    blobs = list_blobs()
    blob_rows = "".join(
        f'<tr><td style="padding:6px 10px;border-bottom:1px solid #222">{name}</td>'
        f'<td style="padding:6px 10px;border-bottom:1px solid #222">'
        f'<a href="/download/{name}" style="color:#00ff41">download</a></td></tr>'
        for name in blobs if not name.startswith("Error")
    ) or '<tr><td colspan="2" style="padding:6px 10px;color:#555">No files uploaded yet</td></tr>'

    error_msg = ""
    if blobs and blobs[0].startswith("Error"):
        error_msg = f'<div style="color:#ff4444;margin-bottom:12px;font-size:.8rem">{blobs[0]}</div>'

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
        .blob-section{{margin-top:24px;background:#111;border:1px solid #222;border-radius:8px;padding:20px}}
        .blob-section h3{{color:#00ff41;margin-bottom:12px;font-size:.9rem;text-transform:uppercase;letter-spacing:1px}}
        input[type=file]{{color:#eee;font-family:monospace;font-size:.85rem}}
        button{{background:#00ff41;color:#000;border:none;padding:8px 16px;border-radius:4px;cursor:pointer;font-family:monospace;font-weight:bold;margin-left:8px}}
        table{{width:100%;border-collapse:collapse;margin-top:12px}}
        th{{text-align:left;padding:6px 10px;color:#555;font-size:.8rem;border-bottom:1px solid #222}}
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
        <div class="card"><h3>VM Info</h3><div class="label" style="line-height:2">OS: Ubuntu 22.04 LTS<br>Size: Standard_B2ls_v2<br>Region: Canada Central<br>Storage: stwebserver0021</div></div>
    </div>

    <div class="blob-section">
        <h3>&#9729; Azure Blob Storage — uploads container</h3>
        {error_msg}
        <form action="/upload" method="post" enctype="multipart/form-data">
            <input type="file" name="file" required>
            <button type="submit">Upload</button>
        </form>
        <table>
            <thead><tr><th>File</th><th>Action</th></tr></thead>
            <tbody>{blob_rows}</tbody>
        </table>
    </div>

    <div class="footer">Auto-refreshing &bull; Built on Azure IaaS &bull; AZ-900 Learning Project</div>
    </body></html>'''

@app.route('/upload', methods=['POST'])
def upload():
    f = request.files.get('file')
    if not f:
        return redirect(url_for('index'))
    client = get_blob_client()
    blob = client.get_blob_client(container=CONTAINER, blob=f.filename)
    blob.upload_blob(f.read(), overwrite=True)
    return redirect(url_for('index'))

@app.route('/download/<path:name>')
def download(name):
    from flask import send_file
    import io
    client = get_blob_client()
    blob = client.get_blob_client(container=CONTAINER, blob=name)
    data = blob.download_blob().readall()
    return send_file(io.BytesIO(data), download_name=name, as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
