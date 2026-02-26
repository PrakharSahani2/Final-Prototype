from pathlib import Path

# Project base directory
BASE_DIR = Path(__file__).parent

# =========================
# Input Paths
# =========================
SCENARIO_CSV_PATH = BASE_DIR / "data" / "scenarios.csv"

# =========================
# Output Paths
# =========================
OUTPUT_DIR = BASE_DIR / "output"
XML_OUTPUT_DIR = OUTPUT_DIR / "generated_xml"
POSTMAN_OUTPUT_DIR = OUTPUT_DIR / "postman_results"
KATALON_SCREENSHOT_DIR = OUTPUT_DIR / "katalon_screenshots"

# Ensure output directories exist
XML_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
POSTMAN_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
KATALON_SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

# =========================
# LLM Configuration (FIXED)
# =========================
LLM_MODEL_NAME = "mistral-7b-instruct"
LLM_QUANTIZATION = "Q4_K_M"

LLM_MAX_TOKENS = 2048
LLM_TEMPERATURE = 0.1

# =========================
# Execution Flags
# =========================
ENABLE_POSTMAN = True
ENABLE_KATALON = True
