import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://urja-ops.flockenergy.tech")
USERNAME = os.getenv("USERNAME", "operator@urja.local")
PASSWORD = os.getenv("PASSWORD", "urja-ops-2026")
