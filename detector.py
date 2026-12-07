import re

# Educational rule-based detector.
# These phrase lists are examples, not a reliable fact-checking database.
SUSPICIOUS_PHRASES = [
    "shocking", "you won't believe", "share immediately", "forward this",
    "secret cure", "100% guaranteed", "breaking!!!", "government hiding",
    "miracle", "without any proof", "doctors hate", "click here"
]

CAUTIOUS_PHRASES = [
    "according to", "official statement", "press release", "reported by",
    "data released", "research published", "police said", "ministry said"
]

def analyze_news(headline: str, content: str) -> dict:
    """Return a transparent rule-based assessment of the supplied text."""
    text = f"{headline} {content}".lower()
    cleaned = re.sub(r"\s+", " ", text).strip()

    if not cleaned:
        return {
            "result": "Needs Verification",
            "score": 0,
            "reason": "Please enter a headline or news content before analysis."
        }

    suspicious_found = [p for p in SUSPICIOUS_PHRASES if p in cleaned]
    cautious_found = [p for p in CAUTIOUS_PHRASES if p in cleaned]
    exclamations = cleaned.count("!")
    all_caps_words = re.findall(r"\b[A-Z]{4,}\b", f"{headline} {content}")

    score = len(suspicious_found) * 2 + min(exclamations, 3) + len(all_caps_words)
    score -= min(len(cautious_found), 2)

    if len(cleaned.split()) < 8:
        result = "Needs Verification"
        reason = "The text is too short to assess meaningfully."
    elif score >= 4:
        result = "Potentially Fake"
        reason = "The text contains several sensational or suspicious patterns."
    elif score <= 0 and cautious_found:
        result = "Looks More Reliable"
        reason = "The text contains reporting or official-source phrases and few warning patterns."
    else:
        result = "Needs Verification"
        reason = "The text does not provide enough evidence for a confident assessment."

    details = []
    if suspicious_found:
        details.append("Suspicious phrases: " + ", ".join(suspicious_found))
    if cautious_found:
        details.append("Reporting phrases: " + ", ".join(cautious_found))
    if not details:
        details.append("No predefined warning or reporting phrases were detected.")

    return {
        "result": result,
        "score": score,
        "reason": reason + " " + " ".join(details)
    }
