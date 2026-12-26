# Lab 1 — DevOps Info Service

## Framework Selection
I chose Flask: the service has only two JSON endpoints, so a small framework with a low learning curve is enough.

| Criterion | Flask | FastAPI | Django |
|---|---|---|---|
| Footprint | small | medium | large |
| Async support | limited (WSGI) | native (ASGI) | supported (ASGI) |
| OpenAPI/docs | extensions | built-in | third-party |
| Learning curve | low | medium | high |

## Best Practices Applied
- Pinned Flask version: the direct dependency is the same on every install.
- Environment variables: configuration changes without editing code.
- Logging: startup and requests are visible with timestamps and levels.
- JSON error responses: clients get one format for success and errors.
- Virtual environment: project packages stay separate from system Python.

## API Documentation
### GET /
~~~console
$ curl -s http://localhost:5000/ | jq .
{
  "endpoints": [
    {
      "description": "Service metadata, host/runtime info, and request details",
      "method": "GET",
      "path": "/"
    },
    {
      "description": "Lightweight liveness/readiness probe",
      "method": "GET",
      "path": "/health"
    }
  ],
  "request": {
    "client_ip": "127.0.0.1",
    "method": "GET",
    "path": "/",
    "user_agent": "curl/8.24.0-rc2"
  },
  "runtime": {
    "current_time": "2026-12-26T00:34:27.442857+00:00",
    "timezone": "UTC",
    "uptime_human": "2 minutes",
    "uptime_seconds": 124
  },
  "service": {
    "description": "DevOps Info Service seed HTTP API",
    "framework": "Flask 3.1.3",
    "name": "devops-info-service",
    "version": "0.1.0"
  },
  "system": {
    "architecture": "x86_64",
    "cpu_count": 2,
    "hostname": "kali",
    "platform": "Linux",
    "platform_version": "#1 SMP PREEMPT_DYNAMIC Debian 6.1.27-1kali1 (2023-05-12)",
    "python_version": "3.14.11"
  }
}

~~~

### GET /health
~~~console
$ curl -s http://localhost:5000/health | jq .
{
  "status": "ok",
  "timestamp": "2026-12-26T00:34:27.501920+00:00",
  "uptime_seconds": 124
}

~~~

## Testing Evidence
~~~console
$ curl -s http://localhost:5000/ | jq .
{
  "endpoints": [
    {
      "description": "Service metadata, host/runtime info, and request details",
      "method": "GET",
      "path": "/"
    },
    {
      "description": "Lightweight liveness/readiness probe",
      "method": "GET",
      "path": "/health"
    }
  ],
  "request": {
    "client_ip": "127.0.0.1",
    "method": "GET",
    "path": "/",
    "user_agent": "curl/8.24.0-rc2"
  },
  "runtime": {
    "current_time": "2026-12-26T00:34:27.549858+00:00",
    "timezone": "UTC",
    "uptime_human": "2 minutes",
    "uptime_seconds": 124
  },
  "service": {
    "description": "DevOps Info Service seed HTTP API",
    "framework": "Flask 3.1.3",
    "name": "devops-info-service",
    "version": "0.1.0"
  },
  "system": {
    "architecture": "x86_64",
    "cpu_count": 2,
    "hostname": "kali",
    "platform": "Linux",
    "platform_version": "#1 SMP PREEMPT_DYNAMIC Debian 6.1.27-1kali1 (2023-05-12)",
    "python_version": "3.14.11"
  }
}

~~~

~~~console
$ curl -s http://localhost:5000/health | jq .
{
  "status": "ok",
  "timestamp": "2026-12-26T00:34:27.606011+00:00",
  "uptime_seconds": 125
}

~~~

~~~console
$ curl -s -o /dev/null -w "HTTP %{http_code}\n" http://localhost:5000/nope
HTTP 404

~~~

Second shell: PORT=8080 python app.py
~~~console
$ curl -s http://localhost:8080/health | jq .
{
  "status": "ok",
  "timestamp": "2026-12-26T00:34:27.706241+00:00",
  "uptime_seconds": 48
}

~~~

~~~console
$ find app_python -maxdepth 2 -type f | sort
app_python/app.py
app_python/docs/LAB01.md
app_python/.gitignore
app_python/README.md
app_python/requirements.txt
app_python/tests/__init__.py
app_python/venv/.gitignore
app_python/venv/pyvenv.cfg

~~~

## Challenges & Solutions
My Kali was partially upgraded: venv could not install pip and curl could not load libldap. I created the venv with --without-pip, installed pip with get-pip.py, then repaired the packages with apt --fix-broken install.

## GitHub Community
golevandrey

kakietoslova
