# DevOps Info Service

## Overview
HTTP service that reports its own metadata and information about its host.

## Prerequisites
Python 3.12+, Linux or macOS.

## Installation
~~~bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
~~~

## Running
~~~bash
python app.py
PORT=8080 python app.py
HOST=127.0.0.1 PORT=3000 python app.py
~~~

## API Endpoints
| Method | Path | Description |
|---|---|---|
| GET | / | Service, system, runtime and request info |
| GET | /health | Liveness/readiness probe |

## Configuration
| Variable | Default | Purpose |
|---|---|---|
| HOST | 0.0.0.0 | Listen address |
| PORT | 5000 | Listen port |
| DEBUG | False | Flask debug mode |
