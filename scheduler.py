from apscheduler.schedulers.blocking import BlockingScheduler
from datetime import datetime
from followup import run_followups

scheduler = BlockingScheduler()

def scheduled_followup():
    print(f"\n[{datetime.now()}] Running scheduled follow-ups...")
    run_followups()

# Run immediately, then day 1, day 3, day 7
scheduler.add_job(scheduled_followup, "interval", days=1, id="day1")
scheduler.add_job(scheduled_followup, "interval", days=3, id="day3")
scheduler.add_job(scheduled_followup, "interval", days=7, id="day7")

print("Scheduler started — follow-ups will run automatically")
print("Press Ctrl+C to stop")

try:
    scheduler.start()
except KeyboardInterrupt:
    print("Scheduler stopped")