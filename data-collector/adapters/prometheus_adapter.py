import os
import aiohttp
from .base_adapter import DataSourceAdapter
from datetime import datetime

PROMETHEUS_URL = os.getenv("PROMETHEUS_URL", "http://prometheus:9090")

class PrometheusAdapter(DataSourceAdapter):
    async def normalize(self, raw_event: dict) -> dict:
        return {
            "event_id": f"prom-{int(datetime.now().timestamp())}",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "source": "prometheus",
            "type": "metric",
            "payload": raw_event
        }

    async def fetch_deployment_frequency(self, repo: str):
        query = f'count by (repo) (increase(deployments_total{{repo="{repo}"}}[7d]))'
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{PROMETHEUS_URL}/api/v1/query", params={"query": query}) as resp:
                data = await resp.json()
                result = data["data"]["result"]
                return float(result[0]["value"][1]) if result else 0.0

    async def fetch_build_duration_avg(self, repo: str):
        query = f'avg(build_duration_seconds{{repo="{repo}"}})'
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{PROMETHEUS_URL}/api/v1/query", params={"query": query}) as resp:
                data = await resp.json()
                result = data["data"]["result"]
                return float(result[0]["value"][1]) if result else 0.0