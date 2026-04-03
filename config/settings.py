import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

# LinkedIn Scraping Settings (Comma-separated)
_keywords = os.getenv(
    "LINKEDIN_KEYWORDS",
    "system administrator, network engineer, devops engineer, cloud architect, "
    "data center technician, infrastructure engineer, site reliability engineer, "
    "IT operations, linux administrator, windows server administrator"
)
LINKEDIN_KEYWORDS = [k.strip() for k in _keywords.split(",") if k.strip()]

_locations = os.getenv("LINKEDIN_LOCATIONS", "Remote, United States, Canada, United Kingdom, Germany")
LINKEDIN_LOCATIONS = [loc.strip() for loc in _locations.split(",") if loc.strip()]

# Application Settings
try:
    SCRAPE_INTERVAL_MINUTES = int(os.getenv("SCRAPE_INTERVAL_MINUTES", "5"))
except ValueError:
    SCRAPE_INTERVAL_MINUTES = 5

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Database Setting
DB_PATH = "jobs.db"
