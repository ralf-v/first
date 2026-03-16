"""Notion integration — fetches tasks and client data from a Notion database."""

from datetime import datetime, timedelta

from notion_client import Client


class NotionClient:
    """Reads tasks / client records from a Notion database."""

    def __init__(self, api_key: str, database_id: str):
        self.client = Client(auth=api_key)
        self.database_id = database_id

    def fetch_tasks(self, days_ahead: int = 7) -> list[dict]:
        """Return tasks from Notion, optionally filtered to the next *days_ahead* days."""
        deadline = (datetime.utcnow() + timedelta(days=days_ahead)).isoformat()

        response = self.client.databases.query(
            database_id=self.database_id,
            sorts=[{"property": "Due Date", "direction": "ascending"}],
        )

        tasks = []
        for page in response.get("results", []):
            props = page.get("properties", {})
            tasks.append(
                {
                    "id": page["id"],
                    "title": self._get_title(props),
                    "status": self._get_select(props, "Status"),
                    "due_date": self._get_date(props, "Due Date"),
                    "priority": self._get_select(props, "Priority"),
                    "client": self._get_text(props, "Client"),
                    "assignee": self._get_people(props, "Assignee"),
                    "url": page.get("url", ""),
                }
            )
        return tasks

    def get_overdue_tasks(self) -> list[dict]:
        """Return tasks whose due date is in the past and status is not Done."""
        today = datetime.utcnow().strftime("%Y-%m-%d")
        response = self.client.databases.query(
            database_id=self.database_id,
            filter={
                "and": [
                    {"property": "Due Date", "date": {"before": today}},
                    {
                        "property": "Status",
                        "select": {"does_not_equal": "Done"},
                    },
                ]
            },
        )

        tasks = []
        for page in response.get("results", []):
            props = page.get("properties", {})
            tasks.append(
                {
                    "id": page["id"],
                    "title": self._get_title(props),
                    "status": self._get_select(props, "Status"),
                    "due_date": self._get_date(props, "Due Date"),
                    "client": self._get_text(props, "Client"),
                    "url": page.get("url", ""),
                }
            )
        return tasks

    # ── Property helpers ─────────────────────────────────────────────

    @staticmethod
    def _get_title(props: dict) -> str:
        for v in props.values():
            if v.get("type") == "title":
                parts = v.get("title", [])
                return parts[0]["plain_text"] if parts else ""
        return ""

    @staticmethod
    def _get_select(props: dict, name: str) -> str:
        prop = props.get(name, {})
        sel = prop.get("select")
        return sel["name"] if sel else ""

    @staticmethod
    def _get_date(props: dict, name: str) -> str:
        prop = props.get(name, {})
        date = prop.get("date")
        return date["start"] if date else ""

    @staticmethod
    def _get_text(props: dict, name: str) -> str:
        prop = props.get(name, {})
        if prop.get("type") == "rich_text":
            parts = prop.get("rich_text", [])
            return parts[0]["plain_text"] if parts else ""
        return ""

    @staticmethod
    def _get_people(props: dict, name: str) -> list[str]:
        prop = props.get(name, {})
        return [p.get("name", "") for p in prop.get("people", [])]
