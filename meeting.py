import json
from datetime import datetime, timedelta
from security import sanitize_input
from llm import generate_message

DB_FILE = "logs/leads_db.json"
MEETINGS_FILE = "logs/meetings_log.txt"

INTEREST_KEYWORDS = [
    "interested", "yes", "sure",
    "let's talk", "can we meet",
    "book", "meeting", "call", "demo",
    "schedule", "sounds good"
]
DISINTEREST_KEYWORDS = [
    "not interested",
    "no thanks", 
    "not now",
    "maybe later"
]

def detect_interest(reply):
    reply_clean = reply.lower()

    # check disinterest first
    for keyword in DISINTEREST_KEYWORDS:
        if keyword in reply_clean:
            return False

    # then interest
    for keyword in INTEREST_KEYWORDS:
        if keyword in reply_clean:
            return True

    return False
def book_meeting(lead):
    # Simulate booking a meeting for next day at 3pm
    meeting_time = datetime.now() + timedelta(days=1)
    meeting_time = meeting_time.replace(hour=15, minute=0, second=0)
    slot = meeting_time.strftime("%A %d %B %Y at 3:00 PM")

    # Generate confirmation message
    message = generate_message(lead, message_type="meeting")

    # Log the meeting
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(MEETINGS_FILE, "a") as f:
        f.write(f"\n{'='*50}\n")
        f.write(f"[{timestamp}] MEETING BOOKED\n")
        f.write(f"Lead: {lead['name']} from {lead['company']}\n")
        f.write(f"Email: {lead['email']}\n")
        f.write(f"Slot: {slot}\n")
        if message:
            f.write(f"Confirmation sent:\n{message}\n")

    # Update lead status in database
    update_status(lead["id"], "meeting_booked")

    print(f"  Meeting booked with {lead['name']} for {slot}")
    return slot

def handle_reply(lead, reply):
    reply = sanitize_input(reply)
    print(f"\n  Reply from {lead['name']}: {reply}")

    if detect_interest(reply):
        print(f"  Interest detected!")
        update_status(lead["id"], "interested")
        slot = book_meeting(lead)
        return f"Meeting booked for {slot}"
    else:
        # Continue conversation
        message = generate_message(lead, message_type="reply")
        update_status(lead["id"], "contacted")
        print(f"  Continuing conversation...")
        return message

def update_status(lead_id, status):
    try:
        with open(DB_FILE, "r") as f:
            db = json.load(f)
        for lead in db:
            if str(lead["id"]) == str(lead_id):
                lead["status"] = status
                break
        with open(DB_FILE, "w") as f:
            json.dump(db, f, indent=2)
    except Exception as e:
        print(f"Could not update status: {e}")