import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

GMAIL_USER = os.getenv("GMAIL_USER")
GMAIL_PASSWORD = os.getenv("GMAIL_PASSWORD")

def send_email(to_email, to_name, subject, body):
    if not GMAIL_USER or not GMAIL_PASSWORD:
        print(f"  Email credentials missing — logging only")
        log_email(to_email, to_name, subject, body)
        return False

    try:
        msg = MIMEMultipart()
        msg["From"] = GMAIL_USER
        msg["To"] = to_email
        msg["Subject"] = subject

        msg.attach(MIMEText(body, "plain"))

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(GMAIL_USER, GMAIL_PASSWORD)
        server.sendmail(GMAIL_USER, to_email, msg.as_string())
        server.quit()

        print(f"  Email sent to {to_name} ({to_email})")
        log_email(to_email, to_name, subject, body)
        return True

    except Exception as e:
        print(f"  Email failed ({e}) — logging only")
        log_email(to_email, to_name, subject, body)
        return False

def log_email(to_email, to_name, subject, body):
    os.makedirs("logs", exist_ok=True)
    with open("logs/emails_log.txt", "a") as f:
        f.write(f"\n{'='*50}\n")
        f.write(f"TO: {to_name} <{to_email}>\n")
        f.write(f"SUBJECT: {subject}\n")
        f.write(f"BODY:\n{body}\n")