import re
import time
from pydantic import BaseModel, field_validator


# Rate limiting - prevents spam abuse
class RateLimiter:
    def __init__(self, max_calls=5, period=60):
        self.max_calls = max_calls
        self.period = period
        self.calls = []

    def is_allowed(self):
        now = time.time()
        # Remove calls older than the period
        self.calls = [c for c in self.calls if now - c < self.period]
        if len(self.calls) < self.max_calls:
            self.calls.append(now)
            return True
        return False


# Input validation - validates lead data using Pydantic
class Lead(BaseModel):
    id: int
    name: str
    email: str
    phone: str = ""
    company: str
    status: str = "new"

    model_config = {"arbitrary_types_allowed": True}

    @field_validator("name")
    @classmethod
    def validate_name(cls, v):
        if not re.match(r"^[a-zA-Z\s]+$", v):
            raise ValueError("Name contains invalid characters")
        return v.strip()

    @field_validator("email")
    @classmethod
    def validate_email(cls, v):
        if "@" not in v or "." not in v:
            raise ValueError("Invalid email address")
        return v.strip().lower()

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v):
        v = v.strip()
        if v and not re.match(r"^\d{10}$", v):
            raise ValueError("Phone must be 10 digits")
        return v

    @field_validator("status")
    @classmethod
    def validate_status(cls, v):
        allowed = ["new", "contacted", "interested", "meeting_booked", "closed"]
        if v.strip() not in allowed:
            raise ValueError(f"Status must be one of {allowed}")
        return v.strip()


# Prompt injection prevention
def sanitize_input(text):
    # Remove common prompt injection patterns
    injection_patterns = [
        r"ignore previous instructions",
        r"ignore all instructions",
        r"you are now",
        r"act as",
        r"pretend you are",
        r"forget everything",
        r"system:",
        r"<script>",
        r"</script>",
    ]

    text_lower = text.lower()
    for pattern in injection_patterns:
        if re.search(pattern, text_lower):
            print(f"WARNING: Potential prompt injection detected: {pattern}")
            text = re.sub(pattern, "", text, flags=re.IGNORECASE)

    return text.strip()


# Auth token check
def verify_auth(token, valid_token):
    if not token or token != valid_token:
        raise PermissionError("Unauthorized: Invalid or missing auth token")
    return True