# data-collector/adapters/gitlab_adapter.py
from .base_adapter import DataSourceAdapter
import uuid
from datetime import datetime

class GitLabAdapter(DataSourceAdapter):
    def normalize(self, raw_event: dict) -> dict:
        user = raw_event.get("user_username", "unknown")
        project = raw_event.get("project", {})
        repo = project.get("path_with_namespace", "unknown")
        commit_id = raw_event.get("commit", {}).get("id", "unknown")
        pr_merge_time_sec = 0
        if "object_attributes" in raw_event:
            pr_merge_time_sec = raw_event["object_attributes"].get("total_time", 0)

        return {
            "event_id": str(uuid.uuid4()),
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "source": "gitlab",
            "type": "commit",
            "payload": {
                "author": user,
                "repo": repo,
                "commit_id": commit_id,
                "pr_merge_time_sec": pr_merge_time_sec
            }
        }
