"""Aggregates data from all integrations and renders an HTML daily summary."""

import logging
from datetime import datetime

from jinja2 import Template

logger = logging.getLogger(__name__)

SUMMARY_TEMPLATE = Template("""\
<!DOCTYPE html>
<html>
<head>
<style>
  body { font-family: 'Segoe UI', Arial, sans-serif; color: #1a1a1a; max-width: 720px; margin: auto; padding: 20px; }
  h1 { color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 8px; }
  h2 { color: #2980b9; margin-top: 28px; }
  h3 { color: #555; }
  .section { background: #f9fafb; border-radius: 8px; padding: 16px; margin-bottom: 16px; }
  .overdue { color: #c0392b; font-weight: 600; }
  .stat { display: inline-block; min-width: 100px; text-align: center; padding: 8px 12px; margin: 4px; background: #eaf2f8; border-radius: 6px; }
  .stat strong { display: block; font-size: 1.3em; color: #2c3e50; }
  table { width: 100%; border-collapse: collapse; margin-top: 8px; }
  th, td { text-align: left; padding: 8px 10px; border-bottom: 1px solid #e0e0e0; }
  th { background: #ecf0f1; font-weight: 600; }
  .badge { padding: 2px 8px; border-radius: 4px; font-size: 0.85em; }
  .badge-active { background: #d4efdf; color: #1e8449; }
  .badge-paused { background: #fdebd0; color: #d68910; }
  .footer { margin-top: 30px; font-size: 0.85em; color: #888; border-top: 1px solid #ddd; padding-top: 10px; }
</style>
</head>
<body>

<h1>Daily Summary — {{ date }}</h1>

{# ── GMAIL ──────────────────────────────────────────────── #}
<h2>📬 Email Highlights</h2>
<div class="section">
  <p><strong>{{ emails | length }}</strong> emails in the last 24 hours</p>
  {% if emails %}
  <table>
    <tr><th>From</th><th>Subject</th></tr>
    {% for e in emails[:15] %}
    <tr>
      <td>{{ e.from }}</td>
      <td>{{ e.subject }}</td>
    </tr>
    {% endfor %}
  </table>
  {% if emails | length > 15 %}
  <p style="color:#888;">… and {{ emails | length - 15 }} more</p>
  {% endif %}
  {% else %}
  <p>No new emails.</p>
  {% endif %}
</div>

{# ── NOTION ─────────────────────────────────────────────── #}
<h2>📋 Tasks &amp; Clients (Notion)</h2>

{% if overdue_tasks %}
<div class="section">
  <h3 class="overdue">⚠️ Overdue Tasks ({{ overdue_tasks | length }})</h3>
  <table>
    <tr><th>Task</th><th>Client</th><th>Due</th><th>Status</th></tr>
    {% for t in overdue_tasks %}
    <tr>
      <td><a href="{{ t.url }}">{{ t.title }}</a></td>
      <td>{{ t.client }}</td>
      <td>{{ t.due_date }}</td>
      <td>{{ t.status }}</td>
    </tr>
    {% endfor %}
  </table>
</div>
{% endif %}

<div class="section">
  <h3>Upcoming Tasks ({{ upcoming_tasks | length }})</h3>
  {% if upcoming_tasks %}
  <table>
    <tr><th>Task</th><th>Client</th><th>Due</th><th>Priority</th><th>Status</th></tr>
    {% for t in upcoming_tasks %}
    <tr>
      <td><a href="{{ t.url }}">{{ t.title }}</a></td>
      <td>{{ t.client }}</td>
      <td>{{ t.due_date }}</td>
      <td>{{ t.priority }}</td>
      <td>{{ t.status }}</td>
    </tr>
    {% endfor %}
  </table>
  {% else %}
  <p>No upcoming tasks.</p>
  {% endif %}
</div>

{# ── INSTANTLY ──────────────────────────────────────────── #}
<h2>🚀 Outreach Campaigns (Instantly)</h2>
{% if campaign_summaries %}
{% for c in campaign_summaries %}
<div class="section">
  <h3>{{ c.name }}
    <span class="badge {% if c.status == 'active' %}badge-active{% else %}badge-paused{% endif %}">
      {{ c.status }}
    </span>
  </h3>
  <div>
    <span class="stat"><strong>{{ c.total_leads }}</strong>Leads</span>
    <span class="stat"><strong>{{ c.emails_sent }}</strong>Sent</span>
    <span class="stat"><strong>{{ c.emails_read }}</strong>Read</span>
    <span class="stat"><strong>{{ c.replies }}</strong>Replies</span>
    <span class="stat"><strong>{{ c.bounced }}</strong>Bounced</span>
  </div>
</div>
{% endfor %}
{% else %}
<div class="section"><p>No campaign data available.</p></div>
{% endif %}

<div class="footer">
  Generated at {{ generated_at }} · Daily Summary Scheduler
</div>
</body>
</html>
""")


def build_summary(
    emails: list[dict],
    upcoming_tasks: list[dict],
    overdue_tasks: list[dict],
    campaign_summaries: list[dict],
) -> str:
    """Render all collected data into an HTML summary string."""
    now = datetime.now()
    return SUMMARY_TEMPLATE.render(
        date=now.strftime("%A, %B %d, %Y"),
        generated_at=now.strftime("%Y-%m-%d %H:%M:%S"),
        emails=emails,
        upcoming_tasks=upcoming_tasks,
        overdue_tasks=overdue_tasks,
        campaign_summaries=campaign_summaries,
    )
