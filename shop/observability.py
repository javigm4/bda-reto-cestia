"""Challenge 1 · The connection to your observability service.

The shop calls only these three functions. It does not know which service you use.
Read the keys from environment variables (file .env). Never write a key in the code.
"""
from __future__ import annotations

from dotenv import load_dotenv
import os
import requests

load_dotenv()

# Write the name of your service, as `make draw` gives it. Example: "PostHog".
SERVICE = "Honeycomb"


def track(event: str, user_id: str, properties: dict) -> None:
    """Send one event of the user `user_id`, with its properties."""

    try:
        payload = {"event": event, "user_id": user_id, **properties}
        key = os.environ["OBSERVABILITY_KEY"]
        host = os.environ["OBSERVABILITY_HOST"]
        response = requests.post(
            f"{host}/1/events/cestia",
            headers={"X-Honeycomb-Team": key},   
            json=payload,                            
            timeout=2,                         
        )
        print(response.status_code, response.text)
    except Exception as error:
        print("ERROR: ", error)
    


def capture_error(error: Exception, user_id: str, properties: dict) -> None:
    """Send one error (exception) that occurred during a request of the user `user_id`."""

    try:
        payload = {"event": "error", "error_type": type(error).__name__, "error_message": str(error), "user_id": user_id, **properties}
        key = os.environ["OBSERVABILITY_KEY"]
        host = os.environ["OBSERVABILITY_HOST"]
        response = requests.post(
            f"{host}/1/events/cestia",
            headers={"X-Honeycomb-Team": key},   
            json=payload,                            
            timeout=2,                         
        )
        print(response.status_code, response.text)
    except Exception as error:
        print("ERROR: ", error)





def flush() -> None:
    """Make sure that all the events are sent. The programs call it before they stop."""
    # It's not necessary bc we send each event immediately, and this is just a practice.
    # In a big shop with lots of events, we should send them together in the background,
    # bc sending them one by one makes the customer wait for each request.
    # Then flush() would send the events that are still pending before the program stops.