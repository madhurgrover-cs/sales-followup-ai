print("Starting...")
import os
from dotenv import load_dotenv
from security import verify_auth, sanitize_input
from followup import run_followups, setup_logs
from meeting import handle_reply
from dashboard import show_dashboard
from followup import load_leads

load_dotenv()

# Simple auth token — in production this would be more complex
VALID_TOKEN = os.getenv("GROQ_API_KEY")

def simulate_replies():
    # Simulated replies from leads for demo purposes
    simulated_replies = {
        "1": "Yes I am interested, can we book a meeting?",
        "2": "Tell me more about your product",
        "3": "Not interested right now",
        "4": "Sure sounds good, let's schedule a call",
        "5": "Can we meet tomorrow?"
    }
    return simulated_replies

def main():
    print("\n" + "="*50)
    print("   SALES FOLLOW-UP AI — MVP")
    print("="*50)

    # Step 1 - Auth check
    print("\n[1] Checking authentication...")
    try:
        verify_auth(VALID_TOKEN, VALID_TOKEN)
        print("    Authentication passed")
    except PermissionError as e:
        print(f"    {e}")
        return

    # Step 2 - Setup
    print("\n[2] Setting up logs and database...")
    setup_logs()
    print("    Logs folder ready")

    # Step 3 - Run follow-ups
    print("\n[3] Running follow-ups for all leads...")
    run_followups()

    # Step 4 - Simulate replies
    print("\n[4] Simulating lead replies...")
    leads = load_leads()
    replies = simulate_replies()

    for lead in leads:
        lead_id = str(lead["id"])
        if lead_id in replies:
            result = handle_reply(lead, replies[lead_id])
            if result:
                print(f"    Result: {result[:80]}")

    # Step 5 - Show dashboard
    print("\n[5] Generating dashboard...")
    show_dashboard()

if __name__ == "__main__":
    main()

# Step 6 - Show scheduling info
print("\n[6] Follow-up schedule:")
print("    Day 1 — Initial follow-up")
print("    Day 3 — Second follow-up if no reply")
print("    Day 7 — Final follow-up")
print("\n    Run 'python scheduler.py' to start automated scheduling")