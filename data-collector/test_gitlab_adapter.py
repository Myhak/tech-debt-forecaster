from .base_adapter import DataSourceAdapter
import uuid
from datetime import datetime

class GitLabAdapter(DataSourceAdapter):
    def normalize(self, raw_event: dict) -> dict:
        # Безопасное извлечение вложенных полей
        def safe_get(d, *keys, default=None):
            for key in keys:
                if isinstance(d, dict) and key in d:
                    d = d[key]
                else:
                    return default
            return d

        return {
            "event_id": str(uuid.uuid4()),
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "source": "gitlab",
            "type": "commit",
            "payload": {
                "author": safe_get(raw_event, "user", "username", default=safe_get(raw_event, "user_username", default="unknown")),
                "repo": safe_get(raw_event, "project", "path_with_namespace", default="unknown"),
                "commit_id": safe_get(raw_event, "commit", "id", default="unknown"),
                "pr_merge_time_sec": safe_get(raw_event, "object_attributes", "total_time", default=0)
            }
        }