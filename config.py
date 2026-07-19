import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Use a model that supports tool calling / structured output on Groq.
# llama-3.3-70b-versatile is a solid default; swap for whatever you have quota for.
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

# Safety valve so the plan<->review loop can't run forever.
MAX_REVISIONS = int(os.getenv("MAX_REVISIONS", "3"))

if not GROQ_API_KEY:
    raise EnvironmentError(
        "GROQ_API_KEY is not set. Add it to your .env file (see .env)."
    )
