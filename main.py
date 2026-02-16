def vastu_advice(query):
    query = query.lower()

    # Kitchen
    if "kitchen" in query:
        return ("Kitchen should ideally be in the southeast direction. "
                "If your kitchen is in the northwest, place a copper vessel filled with water. "
                "Would you like me to share remedies for kitchens in other directions too?")

    # Bedroom
    elif "bedroom" in query or "sleep" in query or "bed" in query:
        return ("The master bedroom is best in the southwest for stability. "
                "If your bedroom is in the northeast, hang a thick curtain and use warm colors. "
                "Do you want me to share tips for guest bedrooms as well?")

    # Pooja Room / Temple
    elif "pooja" in query or "temple" in query or "prayer" in query:
        return ("The pooja room should be in the northeast corner. "
                "If it is elsewhere, keep a copper pyramid or lamp in the northeast. "
                "Would you like me to explain why northeast is considered sacred?")

    # Entrance / Main Door
    elif "entrance" in query or "main door" in query or "gate" in query:
        return ("Main entrance is auspicious in east or north. "
                "If your entrance is in the southwest, place a mirror opposite the door. "
                "Do you want me to share remedies for entrances in other directions?")

    # Living Room
    elif "living room" in query or "hall" in query:
        return ("Living room should be in the northeast or north. "
                "If it is in the southwest, keep indoor plants and bright lighting. "
                "Would you like me to suggest ideal furniture placement too?")

    # Study Room / Office
    elif "study" in query or "office" in query or "work" in query:
        return ("Study/office is best in the west or northeast. "
                "If your desk faces south, place a crystal globe on the desk. "
                "Do you want me to share tips for boosting concentration with Vastu?")

    # Bathroom / Toilet
    elif "bathroom" in query or "toilet" in query or "washroom" in query:
        return ("Bathrooms should be in the northwest or west. "
                "If in the northeast, keep the door closed and place sea salt. "
                "Would you like me to share remedies for bathrooms in other directions?")

    # Staircase
    elif "staircase" in query or "stairs" in query:
        return ("Staircases should be in the southwest, south, or west. "
                "If in the northeast, place a small plant at the base. "
                "Do you want me to explain how staircases affect energy flow?")

    # Remedies (general)
    elif "remedy" in query or "correction" in query:
        return ("General remedies include: mirrors to redirect energy, copper vessels to balance fire, "
                "plants for positivity, and pyramids for harmony. "
                "Would you like me to give remedies for a specific room?")

    # Default fallback
    else:
        return ("I can give Vastu tips for kitchen, bedroom, pooja room, entrance, living room, study room, "
                "bathroom, or staircase. Which one would you like to know about?")


# Conversation loop
print("Bot: Namaste! I am your Vastu guide. 🌸")
print("Bot: I can give you basic Vastu tips for rooms like kitchen, bedroom, pooja room, entrance, living room, study room, bathroom, or staircase.")
print("Bot: Ask me about any of these, and I’ll share advice along with remedies if needed.")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Bot: Namaste! Wishing you harmony and positivity. 🙏")
        break
    response = vastu_advice(user_input)
    print("Bot:", response)