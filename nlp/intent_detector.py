def detect_intent(text):
    """
    Detects intent (weather, market, finance, policy, crop/general) and
    extracts simple entities like location, crop name, policy name.
    """
    text_low = text.lower()
    entities = {}

    # Detect location from phrase "in <location>"
    if " in " in text_low:
        parts = text_low.split(" in ", 1)
        entities["location"] = parts[1].strip()

    if any(word in text_low for word in ["weather", "rain", "mausam", "temperature"]):
        return "weather", entities

    if any(word in text_low for word in ["market", "mandi", "price", "daam"]):
        # Try detect crop
        for crop in ["wheat", "paddy", "maize", "rice", "cotton"]:
            if crop in text_low:
                entities["crop"] = crop
        return "market", entities

    if any(word in text_low for word in ["loan", "finance", "credit"]):
        if "equipment" in text_low:
            entities["loan_type"] = "equipment loan"
        else:
            entities["loan_type"] = "crop loan"
        return "finance", entities

    if any(word in text_low for word in ["scheme", "policy", "yojana", "pm-kisan"]):
        if "pm-kisan" in text_low:
            entities["policy"] = "PM-Kisan"
        return "policy", entities

    if any(word in text_low for word in ["crop", "variety", "beej", "fertilizer"]):
        return "crop", entities

    return "general", entities
