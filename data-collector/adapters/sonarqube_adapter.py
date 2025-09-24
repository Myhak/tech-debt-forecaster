import os
import aiohttp
from .base_adapter import DataSourceAdapter
from datetime import datetime

SONAR_URL = os.getenv("SONAR_URL")
SONAR_TOKEN = os.getenv("SONAR_TOKEN")

class SonarQubeAdapter(DataSourceAdapter):
    async def normalize(self, raw_event: dict) -> dict:
        # Событие от вебхука SonarQube
        project = raw_event.get("project", {})
        return {
            "event_id": f"sonar-{project.get('key', 'unknown')}-{int(datetime.now().timestamp())}",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "source": "sonarqube",
            "type": "analysis",
            "payload": {
                "project_key": project.get("key"),
                "quality_gate": raw_event.get("qualityGate", {}).get("status", "UNKNOWN"),
                "bugs": raw_event.get("measures", {}).get("bugs", 0),
                "code_smells": raw_event.get("measures", {}).get("code_smells", 0),
                "coverage": raw_event.get("measures", {}).get("coverage", 0.0),
                "duplicated_lines_density": raw_event.get("measures", {}).get("duplicated_lines_density", 0.0)
            }
        }

    async def fetch_project_measures(self, project_key: str):
        """Получение метрик по проекту"""
        params = {
            "component": project_key,
            "metricKeys": "bugs,code_smells,coverage,duplicated_lines_density"
        }
        auth = aiohttp.BasicAuth(SONAR_TOKEN, "")
        async with aiohttp.ClientSession(auth=auth) as session:
            async with session.get(f"{SONAR_URL}/api/measures/component", params=params) as resp:
                data = await resp.json()
                measures = {m["metric"]: m["value"] for m in data["component"]["measures"]}
                return {
                    "project_key": project_key,
                    "bugs": int(measures.get("bugs", 0)),
                    "code_smells": int(measures.get("code_smells", 0)),
                    "coverage": float(measures.get("coverage", 0.0)),
                    "duplicated_lines_density": float(measures.get("duplicated_lines_density", 0.0))
                }