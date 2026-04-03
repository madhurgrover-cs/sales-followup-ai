import csv
import os
import json
from datetime import datetime
from security import Lead, sanitize_input
from llm import generate_message
from email_sender import send_email

LOG_FILE = "logs/messages_log.txt"
DB_FILE = "logs/leads_db.json"

def setup_logs():
    os.makedirs("logs", exist_ok=True)
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w") as f:
            json.dump([], f)

def load_leads():
    leads = []
    with open("leads.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                row["id"] = int(row["id"])
                lead = Lead(**row)
                leads.append(dict(lead))
            except Exception as e:
                print(f"  Invalid lead skipped: {e}")
    return leads

def update_lead_status(lead_id, new_status):
    try:
        with open(DB_FILE, "r") as f:
            db = json.load(f)
    except:
        db = []

    updated = False
    for lead in db:
        if str(lead["id"]) == str(lead_id):
            lead["status"] = new_status
            updated = True

    if not updated:
        db.append({"id": str(lead_id), "status": new_status})

    with open(DB_FILE, "w") as f:
        json.dump(db, f, indent=2)

def log_whatsapp(lead, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"\n{'='*50}\n")
        f.write(f"[{timestamp}] WHATSAPP to {lead['name']} ({lead['phone']})\n")
        f.write(f"Company: {lead['company']}\n")
        f.write(f"Message:\n{message}\n")

def run_followups():
    setup_logs()
    leads = load_leads()
    print(f"\nLoaded {len(leads)} leads\n")

    for lead in leads:
        print(f"Processing: {lead['name']} from {lead['company']}...")

        message = generate_message(lead, message_type="followup")

        if message:
            # Send real email
            send_email(
                to_email=lead["email"],
                to_name=lead["name"],
                subject=f"Quick question for {lead['company']}",
                body=message
            )

            # Log WhatsApp simulation
            log_whatsapp(lead, message)

            # Update status
            update_lead_status(lead["id"], "contacted")
            print(f"  Followed up with {lead['name']}")
        else:
            print(f"  Could not generate message for {lead['name']}")

    print("\nAll follow-ups complete!")
    print("Check logs/messages_log.txt for WhatsApp logs")
    print("Check logs/emails_log.txt for email logs")