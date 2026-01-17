# chat_agent.py

def interpret_feedback(text: str):
    text = text.lower()

    if "sad" in text:
        return "less_sad"
    if "boring" in text or "bass" in text:
        return "bass_boring"
    if "slow" in text:
        return "faster"

    return "unknown"
