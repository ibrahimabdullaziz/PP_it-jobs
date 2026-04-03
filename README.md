# IT Infrastructure Job Scraper → Telegram Bot

A lightweight Python automation tool that monitors LinkedIn for the latest **IT Infrastructure & Operations** job opportunities and broadcasts them instantly to a Telegram channel.

## Overview

No API keys. No Selenium. No heavy browser automation. This bot uses LinkedIn's lightweight Guest API to fetch job postings, filters them for IT-ops relevance, deduplicates via SQLite, and forwards Markdown-formatted messages to Telegram 24/7.

**Join the live channel directly**: [t.me/it_jobs_linkedin](https://t.me/it_jobs_linkedin)

### Target Roles

- System Administrator / SysAdmin
- Network Engineer / Network Admin
- DevOps Engineer
- Cloud Architect / Cloud Engineer
- Data Center Technician
- Infrastructure Engineer
- Site Reliability Engineer (SRE)
- IT Operations / IT Support
- Linux / Windows Server Administrator
- Security Engineer / Analyst
- Platform Engineer / NOC Engineer

### Key Features

- **Stateless & Lightweight**: Standard HTTP GET requests via `httpx` — no LinkedIn account or cookies required.
- **Smart Relevance Filter**: Two-layer filtering (title whitelist + exclusion list) ensures only IT Infrastructure roles pass through; software engineering, marketing, and other irrelevant roles are strictly rejected.
- **Smart Date Filter**: Extracts only "Today's" or recent listings to keep your feed relevant.
- **Multi-Location & Keyword Engine**: Searches across an infinite combination of job titles and countries automatically.
- **Deduplication**: Prevents duplicate posts via a local SQLite persistence layer.
- **Async Execution**: Non-blocking asynchronous event loops for high performance.

## Prerequisites & Configuration

The bot is controlled entirely by **Environment Variables**.

### Environment Variables

| Variable                  | Description                                | Example                                                                                             |
| ------------------------- | ------------------------------------------ | --------------------------------------------------------------------------------------------------- |
| `TELEGRAM_BOT_TOKEN`      | Token from `@BotFather`                    | `123456:ABC-DEF...`                                                                                 |
| `TELEGRAM_CHAT_ID`        | Your channel/group ID (prefix with `-100`) | `-100123456789`                                                                                     |
| `LINKEDIN_KEYWORDS`       | Comma-separated search terms               | `system administrator, devops, network engineer, cloud architect, infrastructure, linux, sars, sre` |
| `LINKEDIN_LOCATIONS`      | Comma-separated target regions             | `Egypt, Saudi Arabia, Remote, United States`                                                        |
| `SCRAPE_INTERVAL_MINUTES` | Minutes between scrape cycles              | `10`                                                                                                |
| `LOG_LEVEL`               | Logging verbosity                          | `INFO`                                                                                              |

## Local Quick Start

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: .\venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
cp .env.example .env  # Edit with your credentials

# 4. Launch
python main.py
```

### Example `.env`

```env
TELEGRAM_BOT_TOKEN="your_token_here"
TELEGRAM_CHAT_ID="-100..."
LINKEDIN_KEYWORDS="system administrator, network engineer, devops, cloud architect, infrastructure, linux, windows server, information tech, cyber security, it support, sre"
LINKEDIN_LOCATIONS="Egypt, Saudi Arabia, Remote, United States, Canada, United Kingdom, Germany"
SCRAPE_INTERVAL_MINUTES=10
LOG_LEVEL="INFO"
```

## Docker Deployment

```bash
# Build
docker build -t it-jobs-scraper .

# Run
docker run -d --env-file .env --name it-jobs-scraper it-jobs-scraper
```

## Project Structure

```
├── config/
│   └── settings.py          # Environment config & defaults
├── database/
│   └── repository.py        # SQLite dedup & state management
├── filters/
│   ├── date_filter.py        # Recency filtering
│   └── relevance_filter.py   # IT-ops title/description filtering
├── models/
│   └── job.py                # Job dataclass & Telegram formatting
├── scraper/
│   └── linkedin.py           # LinkedIn Guest API scraper
├── telegram_bot/
│   └── notifier.py           # Telegram notification pipeline
├── main.py                   # Entry point & scheduler
├── Dockerfile                # Production container
├── requirements.txt          # Python dependencies
└── README.md
```

## Filtering Logic

The relevance filter (`filters/relevance_filter.py`) implements strict two-layer filtering:

1. **Exclusion List** — Immediately rejects titles matching patterns like "Software Engineer", "Frontend Developer", "Data Scientist", "Marketing", etc.
2. **Title Whitelist** — Accepts titles matching 50+ IT-ops patterns (SysAdmin, Network Engineer, DevOps, Cloud Architect, SRE, etc.)
3. **Description Scoring** (optional) — For ambiguous titles, scores the job description against 40+ IT-ops keywords (Linux, Cisco, AWS, Terraform, etc.) and accepts if ≥ 2 matches.

## Railway.app Deployment (Free Cloud Hosting)

1. Push this repo to GitHub
2. Connect to [Railway.app](https://railway.app)
3. Add environment variables in the Railway dashboard
4. Deploy — the bot runs as a background worker (no port binding needed)

---

### [PP_it-jobs Repository](https://github.com/ibrahimabdullaziz/PP_it-jobs.git)

**Author**: Ibrahim Abdullaziz  
**Project**: IT Infrastructure Job Scraper (LinkedIn-to-Telegram Automator)
