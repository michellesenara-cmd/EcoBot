WASTE_DATABASE = {
    "banana peel": (
        "Organic waste",
        "Consider composting it or using an approved "
        "organic-waste collection service."
    ),
    "plastic bottle": (
        "Plastic waste",
        "Empty the bottle and follow your local recycling "
        "service's instructions."
    ),
    "cardboard": (
        "Paper and cardboard",
        "Keep cardboard clean and dry before recycling."
    ),
    "glass bottle": (
        "Glass waste",
        "Check whether your local service accepts glass "
        "bottles and handle broken glass carefully."
    ),
    "aluminium can": (
        "Metal waste",
        "Empty the can and check local metal recycling rules."
    ),
    "food waste": (
        "Organic waste",
        "Reduce food waste first, then compost suitable scraps."
    )
}


def get_response(message):
    message = message.lower().strip()

    if any(word in message for word in ["hello", "hi", "hey"]):
        return "Hello! 🌿 How can I help you live more sustainably?"

    if "help" in message:
        return (
            "You can ask me about:\n"
            "• Waste sorting\n"
            "• Recycling\n"
            "• Saving water\n"
            "• Saving electricity\n"
            "• Reducing plastic\n"
            "• Eco-friendly habits\n"
            "• Quiz and challenges"
        )

    # Identify waste items
    for item, details in WASTE_DATABASE.items():
        if item in message:
            category, advice = details
            return f"Category: {category}\nAdvice: {advice}"

    # Environmental advice
    if any(word in message for word in ["water", "tap", "shower"]):
        return (
            "💧 Water-saving tip:\n"
            "Turn off taps when not needed, repair leaks, "
            "and avoid unnecessary water use."
        )

    if any(word in message for word in ["electricity", "energy", "light"]):
        return (
            "⚡ Energy-saving tip:\n"
            "Switch off unused lights and appliances, "
            "and choose energy-efficient equipment."
        )

    if "plastic" in message:
        return (
            "♻️ Plastic tip:\n"
            "Carry reusable bags and bottles. Check local "
            "recycling instructions for plastic packaging."
        )

    if any(word in message for word in ["recycle", "recycling"]):
        return (
            "♻️ Recycling tip:\n"
            "Separate materials according to local rules. "
            "Keep recyclable items clean when required."
        )

    if any(word in message for word in ["tip", "environment", "eco"]):
        return (
            "🌱 Try one of these actions today:\n"
            "1. Carry a reusable water bottle.\n"
            "2. Avoid wasting food.\n"
            "3. Switch off unused lights.\n"
            "4. Reuse items before replacing them."
        )

    return (
        "I'm still learning about that topic! Try asking "
        "about a plastic bottle, banana peel, recycling, "
        "water, or electricity."
    )
