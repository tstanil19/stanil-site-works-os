"""Verify model access without sending a prompt or exposing the credential."""
from urllib.request import build_opener, Request
from urllib.error import HTTPError
from urllib.parse import quote
import os, json
from claude import NoRedirect

def check():
    key = os.getenv("ANTHROPIC_API_KEY")
    if not key:
        return "ANTHROPIC_API_KEY is unavailable. Check the environment's vault binding."
    model = os.getenv("ANTHROPIC_MODEL") or "claude-sonnet-4-6"
    try:
        request = Request("https://api.anthropic.com/v1/models/" + quote(model, safe=""),
                          headers={"x-api-key":key, "anthropic-version":"2023-06-01"})
        with build_opener(NoRedirect).open(request, timeout=15) as response:
            if json.load(response).get("type") == "model":
                return None
        return "Unexpected model response."
    except HTTPError as error:
        return f"Model lookup failed with HTTP {error.code}. Check key and model access."
    except (OSError, ValueError, AttributeError):
        return "Check network access and credential format."

if __name__ == "__main__":
    error = check()
    if error:
        raise SystemExit(error)
    print("Model access verified. No prompt was sent.")
