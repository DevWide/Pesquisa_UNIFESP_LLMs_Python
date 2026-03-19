import os
from dotenv import load_dotenv
load_dotenv()

LLM_PROVIDER    = os.getenv("LLM_PROVIDER", "gemini")
GOOGLE_API_KEY  = os.getenv("GOOGLE_API_KEY", "")
OPENAI_API_KEY  = os.getenv("OPENAI_API_KEY", "")
GEMINI_MODEL    = "gemini-2.5-flash"
OPENAI_MODEL    = "gpt-4o-mini"
TEMPERATURE     = 0.2
MAX_TOKENS      = 4096
OUTPUT_DIR      = "data/resultados"
INPUT_DIR       = "data/requisitos"