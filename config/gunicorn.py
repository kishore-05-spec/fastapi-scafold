import multiprocessing
import os

host = os.getenv("HOST", "0.0.0.0")
port = os.getenv("PORT", "8080")
bind_env = os.getenv("BIND", None)
use_loglevel = os.getenv("LOG_LEVEL", "info")

use_bind = bind_env if bind_env else f"{host}:{port}"

cores = multiprocessing.cpu_count()
WORKERS_PER_CORE = float(os.getenv("WORKERS_PER_CORE", "1"))
DEFAULT_WEB_CONCURRENCY = WORKERS_PER_CORE * cores + 1

web_concurrency = int(os.getenv("WEB_CONCURRENCY", max(int(DEFAULT_WEB_CONCURRENCY), 2)))

bind = use_bind
workers = web_concurrency
worker_class = "uvicorn.workers.UvicornWorker"
keepalive = 120
errorlog = "-"
accesslog = "-"
loglevel = use_loglevel

log_data = {
    "loglevel": loglevel,
    "workers": workers,
    "bind": bind,
    "worker_class": worker_class,
    "cores": cores,
}
