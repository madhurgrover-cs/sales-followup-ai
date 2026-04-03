import random
from security import sanitize_input, RateLimiter

rate_limiter = RateLimiter(max_calls=10, period=60)

FOLLOWUP_TEMPLATES = [
    "Hi {name}, I wanted to reach out to see if {company} would be interested in exploring how we can help boost your sales. Would you be open to a quick chat?",
    "Hello {name}, hope you're doing well! I believe our solution could be a great fit for {company}. Can we schedule a 15-minute call this week?",
    "Hi {name}, I noticed {company} is growing fast — we help companies like yours automate follow-ups and close more deals. Interested in learning more?",
]

REPLY_TEMPLATES = [
    "Great to hear from you {name}! I'd love to show you exactly how we can help {company}. How does tomorrow at 3 PM sound for a quick demo?",
    "Thanks for your interest {name}! I think {company} would really benefit from our platform. Can we book a 20-minute call to discuss further?",
    "Wonderful {name}! Let me share some quick details about how we've helped companies similar to {company}. Are you free for a call this week?",
]

MEETING_TEMPLATES = [
    "Hi {name}, confirming our meeting tomorrow at 3:00 PM. Looking forward to speaking with you about how we can help {company}!",
    "Hello {name}, your meeting is confirmed for tomorrow at 3:00 PM. Can't wait to show you what we can do for {company}!",
]

def generate_message(lead, message_type="followup"):
    if not rate_limiter.is_allowed():
        print("Rate limit reached — waiting before next call")
        return None

    name = sanitize_input(lead["name"])
    company = sanitize_input(lead["company"])

    if message_type == "followup":
        template = random.choice(FOLLOWUP_TEMPLATES)
    elif message_type == "reply":
        template = random.choice(REPLY_TEMPLATES)
    elif message_type == "meeting":
        template = random.choice(MEETING_TEMPLATES)
    else:
        template = random.choice(FOLLOWUP_TEMPLATES)

    return template.format(name=name, company=company)