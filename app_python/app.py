from datetime import datetime, timezone
import logging
import os
import platform
import socket

from flask import Flask, jsonify, request

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("devops-info-service")

START_TIME = datetime.now(timezone.utc)
SERVICE_NAME = "devops-info-service"
SERVICE_VERSION = "0.1.0"
SERVICE_DESCRIPTION = "DevOps Info Service seed HTTP API"
FRAMEWORK_NAME = "Flask 3.1.3"

app = Flask(__name__)


def format_uptime(seconds: int) -> str:
    days, rem = divmod(max(seconds, 0), 86400)
    hours, rem = divmod(rem, 3600)
    minutes, secs = divmod(rem, 60)
    parts = []
    if days:
        parts.append(f"{days} day{'s' if days != 1 else ''}")
    if hours:
        parts.append(f"{hours} hour{'s' if hours != 1 else ''}")
    if minutes:
        parts.append(f"{minutes} minute{'s' if minutes != 1 else ''}")
    if not parts:
        parts.append(f"{secs} second{'s' if secs != 1 else ''}")
    return ", ".join(parts)


def get_env_config() -> tuple[str, int, bool]:
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("DEBUG", "False").lower() == "true"
    return host, port, debug


@app.get("/")
def index():
    now = datetime.now(timezone.utc)
    uptime_seconds = int((now - START_TIME).total_seconds())
    client_ip = request.headers.get("X-Forwarded-For", request.remote_addr or "")
    if "," in client_ip:
        client_ip = client_ip.split(",", 1)[0].strip()

    payload = {
        "service": {
            "name": SERVICE_NAME,
            "version": SERVICE_VERSION,
            "description": SERVICE_DESCRIPTION,
            "framework": FRAMEWORK_NAME,
        },
        "system": {
            "hostname": socket.gethostname(),
            "platform": platform.system(),
            "platform_version": platform.version(),
            "architecture": platform.machine(),
            "cpu_count": os.cpu_count(),
            "python_version": platform.python_version(),
        },
        "runtime": {
            "uptime_seconds": uptime_seconds,
            "uptime_human": format_uptime(uptime_seconds),
            "current_time": now.isoformat(),
            "timezone": "UTC",
        },
        "request": {
            "client_ip": client_ip,
            "user_agent": request.headers.get("User-Agent", ""),
            "method": request.method,
            "path": request.path,
        },
        "endpoints": [
            {
                "path": "/",
                "method": "GET",
                "description": "Service metadata, host/runtime info, and request details",
            },
            {
                "path": "/health",
                "method": "GET",
                "description": "Lightweight liveness/readiness probe",
            },
        ],
    }
    return jsonify(payload), 200


@app.get("/health")
def health():
    now = datetime.now(timezone.utc)
    uptime_seconds = int((now - START_TIME).total_seconds())
    return jsonify(
        {
            "status": "ok",
            "timestamp": now.isoformat(),
            "uptime_seconds": uptime_seconds,
        }
    ), 200


@app.errorhandler(404)
def not_found(error):
    logger.warning("404 Not Found: %s %s", request.method, request.path)
    return jsonify({"error": "not_found", "path": request.path}), 404


@app.errorhandler(500)
def internal_error(error):
    logger.exception("500 Internal Server Error: %s", error)
    return jsonify({"error": "internal_server_error"}), 500


if __name__ == "__main__":
    host, port, debug = get_env_config()
    logger.info("Starting %s on %s:%s (debug=%s)", SERVICE_NAME, host, port, debug)
    app.run(host=host, port=port, debug=debug)
