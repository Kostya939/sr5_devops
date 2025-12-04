from flask import Flask, jsonify
import logging
import time
import socket

app = Flask(__name__)

start_time = time.time()
request_count = 0

# ---------- Logging setup ----------
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# UDP StatsD imitation
STATSD_HOST = "127.0.0.1"
STATSD_PORT = 9999

def send_statsd(message: str):
    """Send message to UDP StatsD imitation server"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.sendto(message.encode(), (STATSD_HOST, STATSD_PORT))


# ---------- Helper ----------
def increment_requests():
    global request_count
    request_count += 1


# ---------- Routes ----------

@app.route("/")
def index():
    increment_requests()
    logging.info("Користувач зайшов на головну сторінку")
    return "Сервіс працює"


@app.route("/error")
def error():
    increment_requests()
    try:
        logging.warning("Маршрут /error викликано — зараз буде помилка")
        1 / 0
    except Exception as e:
        logging.exception("Виникла помилка у /error")
        send_statsd("error: ZeroDivisionError")
        return "Сталася помилка (її залоговано)", 500


@app.route("/status")
def status():
    increment_requests()
    uptime = round(time.time() - start_time, 2)
    data = {
        "uptime_sec": uptime,
        "requests": request_count,
        "status": "OK"
    }
    logging.info("Отримано запит /status")
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)


