# Sales Follow-up AI — MVP

An AI-powered sales follow-up assistant that loads leads from a CSV, generates personalized outreach messages with an LLM (Groq / LLaMA 3), sends them by email, detects interest in replies, automatically books meetings, and displays a sales pipeline dashboard.

> **Note:** This is an MVP/demo. Lead replies are simulated, and WhatsApp messages are logged rather than actually delivered.

## Features

* **AI message generation** — Generates personalized follow-ups, reply responses, and meeting confirmations using the Groq API, with static templates as a fallback.
* **Email sending** — Sends real emails through Gmail SMTP when credentials are configured, or uses log-only mode when they are not.
* **Reply handling** — Detects interest using keywords and advances interested leads to the `interested` stage, where a meeting is booked.
* **Meeting booking** — Simulates a next-day 3:00 PM meeting slot and logs the confirmation.
* **Dashboard** — Displays lead totals, conversion rate, and estimated revenue by lead status.
* **Scheduler** — Automates follow-ups on a day 1 / day 3 / day 7 cadence using APScheduler.
* **Security helpers** — Includes Pydantic lead validation, prompt-injection sanitization, API rate limiting, and a simple authentication-token check.

## Project Structure

| File              | Purpose                                                                                |
| ----------------- | -------------------------------------------------------------------------------------- |
| `main.py`         | Entry point that runs the complete demo flow end to end.                               |
| `followup.py`     | Loads leads, generates and sends follow-ups, logs activity, and updates lead status.   |
| `llm.py`          | Handles Groq LLM calls and template-based fallbacks.                                   |
| `email_sender.py` | Sends emails through Gmail SMTP with a log-only fallback.                              |
| `meeting.py`      | Handles interest detection and meeting booking.                                        |
| `dashboard.py`    | Prints the sales pipeline and revenue dashboard.                                       |
| `scheduler.py`    | Runs scheduled follow-up jobs using APScheduler.                                       |
| `security.py`     | Provides the `Lead` model, `sanitize_input`, `RateLimiter`, and `verify_auth` helpers. |
| `leads.csv`       | Input CSV containing the lead list.                                                    |
| `logs/`           | Generated message, email, meeting logs, and `leads_db.json`.                           |

## Requirements

* Python 3.10+
* A Groq API key for AI-powered message generation
* Gmail credentials for real email delivery (optional)

Install the required packages:

```bash
pip install groq python-dotenv pydantic apscheduler
```

## Configuration

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GMAIL_USER=your_address@gmail.com
GMAIL_PASSWORD=your_gmail_app_password
```

### Environment Variables

| Variable         | Required | Description                                                                                                                                   |
| ---------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `GROQ_API_KEY`   | No       | Used for AI message generation. If omitted, the application falls back to static templates. It is also used as the demo authentication token. |
| `GMAIL_USER`     | No       | Gmail address used for sending emails.                                                                                                        |
| `GMAIL_PASSWORD` | No       | Gmail App Password used for SMTP authentication.                                                                                              |

For Gmail, use a **Google App Password**, not your normal Google account password.

If the Gmail credentials are omitted, emails are written to `logs/emails_log.txt` instead of being sent.

## Usage

### Run the Full Demo

Run the complete flow:

```bash
python main.py
```

The demo performs:

```text
Authentication check
        ↓
Load and validate leads
        ↓
Generate personalized follow-ups
        ↓
Send/log emails
        ↓
Log simulated WhatsApp messages
        ↓
Simulate lead replies
        ↓
Detect interest
        ↓
Book meetings for interested leads
        ↓
Display pipeline dashboard
```

### Start the Scheduler

To run the automated follow-up scheduler:

```bash
python scheduler.py
```

The scheduler follows a day 1 / day 3 / day 7 follow-up cadence.

## How It Works

1. `main.py` verifies the authentication token and creates the `logs/` directory if needed.
2. `run_followups()` loads leads from `leads.csv`, validates them, generates a personalized follow-up, sends or logs the email, records the WhatsApp simulation, and marks the lead as `contacted`.
3. `main.py` simulates replies from leads.
4. `handle_reply()` sanitizes each reply and passes it to `detect_interest()`.
5. Interested leads are moved to the `interested` stage and receive a simulated meeting booking.
6. Leads that are not interested continue through the follow-up conversation.
7. `show_dashboard()` reads `logs/leads_db.json` and displays pipeline metrics.

## Outputs

The application generates the following files inside `logs/`:

| File               | Purpose                                         |
| ------------------ | ----------------------------------------------- |
| `messages_log.txt` | Logs simulated WhatsApp messages.               |
| `emails_log.txt`   | Logs email sends and fallback actions.          |
| `meetings_log.txt` | Logs booked meetings and confirmation messages. |
| `leads_db.json`    | Stores lead information and status tracking.    |

## Example Pipeline

The dashboard tracks leads across different stages, including:

```text
New
 ↓
Contacted
 ↓
Interested
 ↓
Meeting Booked
```

This allows the application to estimate conversion performance and potential revenue across the pipeline.

## Security

The project includes several basic security mechanisms:

* **Input validation** using Pydantic models.
* **Prompt-injection sanitization** before processing lead replies.
* **API rate limiting** to restrict repeated requests.
* **Authentication checks** using a simple token mechanism.
* **Environment variables** for API keys and email credentials.

Keep your `.env` file private and make sure it is included in `.gitignore`.

Never commit API keys, Gmail credentials, or generated log data containing sensitive information.

## Notes & Limitations

* Lead replies are simulated for the MVP.
* WhatsApp delivery is simulated through logging and does not send real WhatsApp messages.
* Interest detection is keyword-based rather than model-driven.
* Meeting scheduling uses a simulated next-day 3:00 PM slot.
* `leads_db.json` is the only persistence layer; there is currently no external database.
* Gmail SMTP is optional and falls back to logging when credentials are unavailable.

## Future Improvements

Possible next steps for turning this MVP into a production system include:

* Real WhatsApp integration.
* Real calendar integration for meeting availability.
* LLM-based reply classification instead of keyword matching.
* Persistent database storage.
* Web-based dashboard.
* Background task queue for large lead lists.
* More robust authentication and authorization.
* Email analytics such as opens, replies, and conversion tracking.
