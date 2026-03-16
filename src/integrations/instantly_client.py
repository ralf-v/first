"""Instantly.ai integration — fetches campaign analytics and lead activity."""

import requests

BASE_URL = "https://api.instantly.ai/api/v1"


class InstantlyClient:
    """Reads campaign and lead data from the Instantly.ai API."""

    def __init__(self, api_key: str):
        self.api_key = api_key

    def _get(self, endpoint: str, params: dict | None = None) -> dict:
        params = params or {}
        params["api_key"] = self.api_key
        resp = requests.get(f"{BASE_URL}/{endpoint}", params=params, timeout=30)
        resp.raise_for_status()
        return resp.json()

    def list_campaigns(self) -> list[dict]:
        """Return all campaigns."""
        data = self._get("campaign/list")
        campaigns = []
        for c in data if isinstance(data, list) else data.get("data", []):
            campaigns.append(
                {
                    "id": c.get("id", ""),
                    "name": c.get("name", ""),
                    "status": c.get("status", ""),
                }
            )
        return campaigns

    def get_campaign_summary(self, campaign_id: str) -> dict:
        """Return analytics summary for a single campaign."""
        data = self._get("analytics/campaign/summary", {"campaign_id": campaign_id})
        return {
            "campaign_id": campaign_id,
            "total_leads": data.get("total_leads", 0),
            "contacted": data.get("contacted", 0),
            "emails_sent": data.get("emails_sent", 0),
            "emails_read": data.get("emails_read", 0),
            "replies": data.get("replied", 0),
            "bounced": data.get("bounced", 0),
        }

    def get_all_campaign_summaries(self) -> list[dict]:
        """Fetch summaries for every campaign."""
        campaigns = self.list_campaigns()
        summaries = []
        for c in campaigns:
            stats = self.get_campaign_summary(c["id"])
            stats["name"] = c["name"]
            stats["status"] = c["status"]
            summaries.append(stats)
        return summaries

    def get_recent_leads(self, campaign_id: str, limit: int = 20) -> list[dict]:
        """Return recently added leads for a campaign."""
        data = self._get(
            "lead/list", {"campaign_id": campaign_id, "limit": limit}
        )
        leads = []
        for lead in data if isinstance(data, list) else data.get("data", []):
            leads.append(
                {
                    "email": lead.get("email", ""),
                    "first_name": lead.get("first_name", ""),
                    "last_name": lead.get("last_name", ""),
                    "status": lead.get("status", ""),
                    "company": lead.get("company_name", ""),
                }
            )
        return leads
