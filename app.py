
from flask import Flask, render_template, Response
from datetime import datetime
import socket
import time
import csv
import io

app = Flask(__name__)

DEVICES = [
    ("NetWatch Server", "127.0.0.1", 5000),
    ("Local Test Server", "127.0.0.1", 8001),
    ("Offline Test Service", "127.0.0.1", 65534)
]


def check_device(name, host, port):
    start = time.perf_counter()

    try:
        with socket.create_connection((host, port), timeout=2):
            latency = round(
                (time.perf_counter() - start) * 1000, 2
            )
            status = "Online"

    except OSError:
        status = "Offline"
        latency = None

    return {
        "name": name,
        "host": f"{host}:{port}",
        "status": status,
        "latency": latency
    }


def get_results():
    return [
        check_device(name, host, port)
        for name, host, port in DEVICES
    ]


@app.route("/")
def dashboard():
    results = get_results()
    online = sum(
        device["status"] == "Online"
        for device in results
    )

    return render_template(
        "index.html",
        devices=results,
        total=len(results),
        online=online,
        offline=len(results) - online,
        timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )


@app.route("/report")
def report():
    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Device", "Endpoint", "Status",
        "TCP Latency (ms)", "Checked At"
    ])

    for device in get_results():
        writer.writerow([
            device["name"],
            device["host"],
            device["status"],
            device["latency"],
            datetime.now().isoformat()
        ])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=network_report.csv"
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, threaded=True)
