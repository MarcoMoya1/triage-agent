tickets = [
    {"id": 1, "text": "I forgot my password and I'm locked out"},
    {"id": 2, "text": "The whole office lost internet"},
    {"id": 3, "text": "Can I get a second monitor?"},
    {"id": 4, "text": "Wifi keeps dropping for everyone"},
    {"id": 5, "text": "I can't log in to my email"},
    {"id": 6, "text": "My monitor is fine but the internet is down"},
    {"id": 7, "text": "The printer is on fire"},
    {"id": 8, "text": "I can't get online and I present in 10 minutes"},
]

def categorize(text):
    # TODO: return "access", "network",
    # "hardware" or "other"
    text = text.lower
    if "password" in text or "locked out" in text or "forgot my" in text or "log in" in text:
        return "access"
    elif "internet" in text or "not loading" in text or "wifi" in text or "on fire" in text:
        return "network"
    elif "monitor" in text or "printer" in text:
        return "hardware"
    else:
        return "other"

def prioritize(category):
    if category == "network":
        return "high"
    elif category == "hardware":
        return "low"
    elif category == "access":
        return "medium"

for ticket in tickets:
    category = categorize(ticket["text"])
    print(ticket["id"], category, prioritize(category))