import re

def extract_topic(text):
    match = re.search(r"\b(dog|cat|car|apple|lion|.*)\b", text.lower())
    return match.group(0) if match else None