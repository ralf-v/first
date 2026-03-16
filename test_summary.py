#!/usr/bin/env python3
"""Generate a test summary with mock data from the past week."""

from datetime import datetime, timedelta
from src.utils.summary_builder import build_summary

# ── Mock Gmail data (last week's emails) ─────────────────────────────
emails = [
    {"from": "Sarah Chen <sarah@acmecorp.com>", "subject": "Re: Q1 Campaign Results — Updated Deck", "snippet": "Hi, attached is the updated deck with the latest numbers...", "date": "Mon, 09 Mar 2026 09:12:00 -0500"},
    {"from": "James Miller <james@brightwave.io>", "subject": "Contract Renewal — BrightWave Q2", "snippet": "Looking forward to continuing our partnership. Let's schedule a call...", "date": "Mon, 09 Mar 2026 11:45:00 -0500"},
    {"from": "Notion <notify@notion.so>", "subject": "3 tasks due this week", "snippet": "You have 3 tasks due this week in your workspace...", "date": "Mon, 09 Mar 2026 08:00:00 -0500"},
    {"from": "David Park <david@novastartup.com>", "subject": "Onboarding Kickoff — Nova Startup", "snippet": "Excited to get started! Can we do a kickoff call Wednesday?", "date": "Tue, 10 Mar 2026 10:30:00 -0500"},
    {"from": "LinkedIn <notifications@linkedin.com>", "subject": "5 new profile views this week", "snippet": "Your profile was viewed by people at Google, Meta...", "date": "Tue, 10 Mar 2026 14:00:00 -0500"},
    {"from": "Maria Gonzalez <maria@zenithdigital.com>", "subject": "Invoice #1042 — March Retainer", "snippet": "Please find attached the invoice for March services...", "date": "Wed, 11 Mar 2026 08:22:00 -0500"},
    {"from": "Alex Turner <alex@acmecorp.com>", "subject": "Feedback on Landing Page Mockups", "snippet": "The team reviewed the mockups and we have some notes...", "date": "Wed, 11 Mar 2026 15:10:00 -0500"},
    {"from": "Stripe <receipts@stripe.com>", "subject": "Payment received — $4,500.00", "snippet": "You received a payment of $4,500.00 from BrightWave Inc...", "date": "Thu, 12 Mar 2026 09:00:00 -0500"},
    {"from": "Rachel Kim <rachel@brightwave.io>", "subject": "Re: Social Media Calendar — March", "snippet": "Approved! Let's go ahead and schedule everything...", "date": "Thu, 12 Mar 2026 11:33:00 -0500"},
    {"from": "Carlos Ruiz <carlos@novastartup.com>", "subject": "Brand Guidelines Document", "snippet": "Sharing our brand guidelines for your reference...", "date": "Thu, 12 Mar 2026 16:45:00 -0500"},
    {"from": "Sarah Chen <sarah@acmecorp.com>", "subject": "Monthly Check-in Agenda", "snippet": "Here's the agenda for our monthly sync on Friday...", "date": "Fri, 13 Mar 2026 08:50:00 -0500"},
    {"from": "Google Calendar <calendar@google.com>", "subject": "Reminder: AcmeCorp Monthly Sync @ 2pm", "snippet": "AcmeCorp Monthly Sync is starting in 30 minutes...", "date": "Fri, 13 Mar 2026 13:30:00 -0500"},
    {"from": "David Park <david@novastartup.com>", "subject": "Re: Onboarding Kickoff — Meeting Notes", "snippet": "Great kickoff! Here are the notes and next steps...", "date": "Fri, 13 Mar 2026 17:20:00 -0500"},
    {"from": "Instantly <noreply@instantly.ai>", "subject": "Weekly Campaign Report", "snippet": "Your campaigns sent 1,245 emails this week with a 42% open rate...", "date": "Sat, 14 Mar 2026 07:00:00 -0500"},
    {"from": "James Miller <james@brightwave.io>", "subject": "Re: Contract Renewal — Signed!", "snippet": "Signed and returned. Excited for Q2!", "date": "Sat, 14 Mar 2026 10:15:00 -0500"},
]

# ── Mock Notion data (overdue tasks) ─────────────────────────────────
overdue_tasks = [
    {"title": "Finalize Q1 performance report", "client": "AcmeCorp", "due_date": "2026-03-10", "status": "In Progress", "url": "https://notion.so/task-001"},
    {"title": "Send revised invoice #1038", "client": "Zenith Digital", "due_date": "2026-03-08", "status": "To Do", "url": "https://notion.so/task-002"},
    {"title": "Review ad creatives for spring campaign", "client": "BrightWave", "due_date": "2026-03-12", "status": "In Progress", "url": "https://notion.so/task-003"},
]

# ── Mock Notion data (upcoming tasks) ────────────────────────────────
upcoming_tasks = [
    {"title": "Launch email drip sequence", "client": "Nova Startup", "due_date": "2026-03-17", "priority": "High", "status": "To Do", "url": "https://notion.so/task-004"},
    {"title": "Prepare April content calendar", "client": "AcmeCorp", "due_date": "2026-03-18", "priority": "Medium", "status": "To Do", "url": "https://notion.so/task-005"},
    {"title": "Client onboarding call — Nova Startup", "client": "Nova Startup", "due_date": "2026-03-18", "priority": "High", "status": "In Progress", "url": "https://notion.so/task-006"},
    {"title": "Design social media templates", "client": "BrightWave", "due_date": "2026-03-19", "priority": "Medium", "status": "To Do", "url": "https://notion.so/task-007"},
    {"title": "Monthly retainer billing — all clients", "client": "All", "due_date": "2026-03-20", "priority": "High", "status": "To Do", "url": "https://notion.so/task-008"},
    {"title": "SEO audit report", "client": "Zenith Digital", "due_date": "2026-03-21", "priority": "Low", "status": "To Do", "url": "https://notion.so/task-009"},
    {"title": "Quarterly strategy deck", "client": "AcmeCorp", "due_date": "2026-03-22", "priority": "Medium", "status": "To Do", "url": "https://notion.so/task-010"},
]

# ── Mock Instantly data (campaign summaries) ─────────────────────────
campaign_summaries = [
    {"name": "AcmeCorp — Spring Promo Outreach", "status": "active", "campaign_id": "c-001", "total_leads": 2450, "contacted": 1820, "emails_sent": 3640, "emails_read": 1528, "replies": 187, "bounced": 42},
    {"name": "BrightWave — Partner Referral Campaign", "status": "active", "campaign_id": "c-002", "total_leads": 890, "contacted": 670, "emails_sent": 1340, "emails_read": 614, "replies": 93, "bounced": 15},
    {"name": "Nova Startup — Launch Announcement", "status": "active", "campaign_id": "c-003", "total_leads": 1200, "contacted": 450, "emails_sent": 450, "emails_read": 225, "replies": 34, "bounced": 8},
    {"name": "Zenith Digital — Cold Outreach Q1", "status": "paused", "campaign_id": "c-004", "total_leads": 3100, "contacted": 3100, "emails_sent": 6200, "emails_read": 2480, "replies": 310, "bounced": 95},
]

# ── Build and save ───────────────────────────────────────────────────
html = build_summary(emails, upcoming_tasks, overdue_tasks, campaign_summaries)

with open("test_summary.html", "w") as f:
    f.write(html)

print(f"Test summary generated: test_summary.html ({len(html)} bytes)")
print(f"Emails: {len(emails)}")
print(f"Overdue tasks: {len(overdue_tasks)}")
print(f"Upcoming tasks: {len(upcoming_tasks)}")
print(f"Campaigns: {len(campaign_summaries)}")
