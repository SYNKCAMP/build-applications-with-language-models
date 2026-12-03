"""Connects the app to a language model. You don't need to change this file.

It reads these settings from the .env file in the kit folder:
  API_KEY        your free key (Gemini or Groq), or "ollama" for the offline path
  BASE_URL       the provider's OpenAI-compatible address
  MODEL          the model the app uses unless you name another one
  PAUSE_SECONDS  seconds to wait between calls (2 if you leave it out)

The pause keeps a free key under its per-minute limit.
After a 429 error ("too many requests") or a 5xx error such as 503
("the model is overloaded"), the openai package waits and tries again,
up to 3 times.
"""
import os
import time

from dotenv import load_dotenv
from openai import DefaultHttpxClient, OpenAI

load_dotenv()  # copies the lines in .env into environment variables

if not os.getenv("API_KEY"):
    raise SystemExit("API_KEY is missing. Copy .env.example to .env, then paste your key after API_KEY=")

MODEL = os.getenv("MODEL", "gemini-3.5-flash-lite")
PAUSE_SECONDS = float(os.getenv("PAUSE_SECONDS", "2"))

_last_call = 0.0


def _pause(request):
    """Waits until PAUSE_SECONDS have passed since the last call."""
    global _last_call
    wait = PAUSE_SECONDS - (time.monotonic() - _last_call)
    if wait > 0:
        time.sleep(wait)
    _last_call = time.monotonic()


client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
    max_retries=3,
    timeout=60,
    http_client=DefaultHttpxClient(event_hooks={"request": [_pause]}),  # runs _pause before each request
)
