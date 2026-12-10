import os
import time
from dotenv import load_dotenv

# Loads variables from the .env file into Python
load_dotenv()

# Reads settings safely from .env (defaults to mock mode = True)
USE_MOCK_AI = os.getenv("USE_MOCK_AI", "true").lower() == "true"
ADAPTION_API_KEY = os.getenv("ADAPTION_API_KEY", "")


def get_mock_response(text: str, selected_mode: str) -> str:
    """Returns a pretend AI response while the real model is being trained."""
    time.sleep(1.5)

    if "crash" in text.lower():
        raise ValueError("Simulated model connection error!")

    if selected_mode == "Explain Simply":
        return f"**Simple Explanation:** You asked about *'{text}'*. Think of it like a helpful bridge connecting two parts of a system."
    elif selected_mode == "Summarize":
        word_count = len(text.split())
        return f"**Summary:** Your text has {word_count} words. Main takeaway: {text[:80]}..."
    else:
        return (
            "**Action Steps:**\n"
            f"1. Understand the goal behind: *{text[:50]}*\n"
            "2. Break it into small testable pieces.\n"
            "3. Test and review with your team."
        )


def call_adaption_model(text: str, selected_mode: str) -> str:
    """Placeholder for the real Adaption-trained model."""
    if not ADAPTION_API_KEY or ADAPTION_API_KEY == "your_secret_key_will_go_here_later":
        raise RuntimeError("Missing real ADAPTION_API_KEY in .env file.")

    # Once Vidurvarshan provides the official Adaption integration details,
    # we will replace this error with the real API/model call.
    raise NotImplementedError(
        "Real Adaption model is not connected yet. Waiting for official integration details from Vidurvarshan."
    )


def get_ai_response(text: str, selected_mode: str) -> str:
    """Chooses between Mock AI and the real Adaption model based on .env."""
    if USE_MOCK_AI:
        return get_mock_response(text, selected_mode)
    return call_adaption_model(text, selected_mode)