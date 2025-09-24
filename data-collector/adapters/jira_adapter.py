import os
import aiohttp
from .base_adapter import DataSourceAdapter
from datetime import datetime, timedelta

JIRA_URL = os.getenv("JIRA_URL")
JIRA_USER = os.getenv("JIRA_USER")
JIRA_TOKEN = os.getenv("JIRA_TOKEN")

class JiraAdapter(DataSourceAdapter):
    async def normalize(self, raw_event: dict) -> dict:
        # В реальности: вызов Jira REST API
        # Здесь — заглушка на основе события
        issue_type = raw_event.get("issue_event_type_name", "unknown")
        return {
            "event_id": raw_event.get("webhookEvent", "jira-event") + "-" + str(int(datetime.now().timestamp())),
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "source": "jira",
            "type": "issue",
            "payload": {
                "issue_key": raw_event.get("issue", {}).get("key", "UNKNOWN"),
                "issue_type": issue_type,
                "is_refactoring": "refactor" in issue_type.lower() or "debt" in issue_type.lower(),
                "resolution_time_sec": raw_event.get("issue", {}).get("fields", {}).get("timeestimate", 0)
            }
        }

    async def fetch_recent_issues(self, project: str, days: int = 7):
        """Фоновая синхронизация задач Jira"""
        since = (datetime.utcnow() - timedelta(days=days)).strftime("%Y-%m-%d")
        jql = f"project = {project} AND updated >= {since}"
        async with aiohttp.ClientSession(auth=aiohttp.BasicAuth(JIRA_USER, JIRA_TOKEN)) as session:
            async with session.get(f"{JIRA_URL}/rest/api/2/search?jql={jql}") as resp:
                data = await resp.json()
                return [self.normalize_issue(issue) for issue in data.get("issues", [])]

    def normalize_issue(self, issue: dict) -> dict:
        return {
            "event_id": f"jira-issue-{issue['id']}",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "source": "jira",
            "type": "issue",
            "payload": {
                "issue_key": issue["key"],
                "issue_type": issue["fields"]["issuetype"]["name"],
                "is_refactoring": "Refactoring" in issue["fields"].get("labels", []),
                "resolution_time_sec": issue["fields"].get("timeoriginalestimate", 0)
            }
        }