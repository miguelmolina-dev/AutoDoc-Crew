import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()

# Base Directory
BASE_DIR = Path(__file__).resolve().parent.parent

# --- LLM Configuration (Optimized for Laptop/Ollama) ---
# DeepSeek-R1 via Ollama
LLM_CONFIG = {
    "model": os.getenv("MODEL_NAME", "deepseek-r1:7b"), # Using 7b or 1.3b is better for laptops
    "base_url": os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    "temperature": 0.2,  # Lower temperature for more stable documentation
    "timeout": 120,      # Give the laptop time to think
}

# --- Documentation Preferences ---
DOC_SETTINGS = {
    "languages": ["English", "Spanish"],
    "preserve_identifiers": True,  # Crucial: Do not translate function/variable names
    "output_format": "markdown",
}

# --- Paths ---
PATHS = {
    "output_dir": Path("Documentation_Set"),  # Fancy name updated!
    "static_dir": "static"
}

# Ensure output directory exists
PATHS["output_dir"].mkdir(parents=True, exist_ok=True)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")