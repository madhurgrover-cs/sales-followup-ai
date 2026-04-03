import json
import csv
from datetime import datetime

DB_FILE = "logs/leads_db.json"

def load_db():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def load_leads():
    leads = []
    with open("leads.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            leads.append(row)
    return leads

def show_dashboard():
    leads = load_leads()
    db = load_db()

    total_leads = len(leads)
    contacted = len([l for l in db if l["status"] == "contacted"])
    interested = len([l for l in db if l["status"] == "interested"])
    meetings = len([l for l in db if l["status"] == "meeting_booked"])

    conversion_rate = (meetings / total_leads * 100) if total_leads > 0 else 0
    avg_deal = 5000
    estimated_revenue = meetings * avg_deal

    print("\n" + "=" * 50)
    print("   SALES FOLLOW-UP AI — DASHBOARD")
    print("=" * 50)
    print(f"  Total leads:        {total_leads}")
    print(f"  Contacted:          {contacted}")
    print(f"  Interested:         {interested}")
    print(f"  Meetings booked:    {meetings}")
    print(f"  Conversion rate:    {conversion_rate:.1f}%")
    print(f"  Estimated revenue:  ${estimated_revenue:,}")
    print("=" * 50)
    print(f"  Report generated:   {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)

    print("\n  Lead Status Breakdown:")
    print(f"  {'Name':<20} {'Company':<20} {'Status':<20}")
    print(f"  {'-'*60}")

    status_map = {l["id"]: l["status"] for l in db}
    for lead in leads:
        status = status_map.get(lead["id"], "new")
        print(f"  {lead['name']:<20} {lead['company']:<20} {status:<20}")

    print("=" * 50 + "\n")
    