# WhatsApp Auto Lead Responder and CRM Logger

Answers incoming WhatsApp messages through Twilio, using keyword templates or an AI reply, and records each contact and conversation.

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| Backend | Flask, Flask-SQLAlchemy, Flask-Limiter |
| AI | Groq LLM API |
| Messaging | Twilio WhatsApp, email alerts |
| Deployment | Vercel |

## Architecture

```mermaid
flowchart LR
  U[WhatsApp user] --> T[Twilio] -->|signed webhook| W[Flask webhook]
  W --> P[Message processor]
  P --> K[Keyword matcher]
  P --> A[AI service: Groq]
  P --> D[(SQLite)]
  P --> E[Email alert]
  P -->|reply| T
```

## Components

| Part | What it does |
|---|---|
| `app/api` | Webhook and request validation |
| `app/services` | Matching, replies, contacts, email, WhatsApp |
| `app/repositories` | Database access |
| `app/models` | Database tables |
| `scripts` | Template seeding and webhook test |

## Run it

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env           # then fill in the values
python seed_db.py
python run.py
```

## Access

Every page and endpoint needs a username and password. Set them in `.env` (or your host's environment settings), never in the code:

```
APP_USERS=name1:a-long-password,name2:another-long-password
```

If `APP_USERS` is empty, nobody can sign in. Use HTTPS when deployed.

The Twilio webhook (`/webhook/whatsapp`) is verified by Twilio's signature, so it needs `TWILIO_AUTH_TOKEN`. If a proxy changes the address, set `PUBLIC_WEBHOOK_URL` to the address configured in Twilio.

## Notes

`scripts/test_webhook.py` sends unsigned requests, which are now rejected.
