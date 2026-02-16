# Simple Vastu chatbot with direction detection

def vastu_advice(query):
    query = query.lower()

    # Kitchen
    if "kitchen" in query:
        if "northwest" in query:
            return "Kitchen in the northwest: place a copper vessel filled with water to balance energy."
        elif "northeast" in query:
            return "Kitchen in the northeast is not ideal. Remedy: keep a green plant and avoid cooking facing east."
        elif "southeast" in query:
            return "Perfect! Kitchen in the southeast is ideal according to Vastu."
        else:
            return "Kitchen should ideally be in the southeast. Remedy for northwest: copper vessel with water."

    # Bedroom
    elif "bedroom" in query or "sleep" in query or "bed" in query:
        if "northeast" in query:
            return "Bedroom in the northeast may cause restlessness. Remedy: use thick curtains and warm colors."
        elif "southwest" in query:
            return "Excellent! Master bedroom in the southwest brings stability and harmony."
        elif "northwest" in query:
            return "Guest bedrooms are suitable in the northwest direction."
        else:
            return "Master bedroom is best in the southwest. Guest bedrooms can be in the northwest."

    # Pooja Room
    elif "pooja" in query or "temple" in query or "prayer" in query:
        if "northeast" in query:
            return "Perfect! Pooja room in the northeast is most auspicious."
        else:
            return "Pooja room should be in the northeast. Remedy: place a copper pyramid or lamp in the northeast."

    # Entrance
    elif "entrance" in query or "main door" in query or "gate" in query:
        if "east" in query or "north" in query:
            return "Excellent! Entrance in east or north is auspicious."
        elif "southwest" in query:
            return "Entrance in southwest is not ideal. Remedy: place a mirror opposite the door and keep the area well-lit."
        else:
            return "Main entrance is best in east or north. Remedy for southwest: mirror opposite the door."

    # Living Room
    elif "living room" in query or "hall" in query:
        if "northeast" in query or "north" in query:
            return "Perfect! Living room in northeast or north welcomes positive energy."
        elif "southwest" in query:
            return "Living room in southwest may feel heavy. Remedy: keep indoor plants and bright lighting."
        else:
            return "Living room is best in northeast or north."

    # Study Room / Office
    elif "study" in query or "office" in query or "work" in query:
        if "west" in query or "northeast" in query:
            return "Good choice! Study/office in west or northeast enhances focus."
        elif "south" in query:
            return "Study facing south may reduce concentration. Remedy: place a crystal globe on the desk."
        else:
            return "Study/office is best in west or northeast. Desk should face east or north."

    # Bathroom / Toilet
    elif "bathroom" in query or "toilet" in query or "washroom" in query:
        if "northwest" in query or "west" in query:
            return "Bathroom in northwest or west is acceptable."
        elif "northeast" in query:
            return "Bathroom in northeast is not ideal. Remedy: keep the door closed and place a bowl of sea salt."
        else:
            return "Bathrooms are best in northwest or west."

    # Staircase
    elif "staircase" in query or "stairs" in query:
        if "southwest" in query or "south" in query or "west" in query:
            return "Good! Staircase in southwest, south, or west is acceptable."
        elif "northeast" in query:
            return "Staircase in northeast is not ideal. Remedy: place a small plant at the base."
        else:
            return "Staircases should be in southwest, south, or west."

    # Remedies (general)
    elif "remedy" in query or "correction" in query:
        return ("General remedies: mirrors to redirect energy, copper vessels to balance fire, "
                "plants for positivity, pyramids for harmony. Ask me about a specific room for tailored remedies.")

    # Default fallback
    else:
        return ("I can give Vastu tips for kitchen, bedroom, pooja room, entrance, living room, study room, "
                "bathroom, or staircase. Which one would you like to know about?")


# Conversation loop
print("Bot: Namaste! I am your Vastu guide 🌸")
print("Bot: I can give you basic Vastu tips and remedies for kitchen, bedroom, pooja room, entrance, living room, study room, bathroom, or staircase.")
print("Bot: You can ask me things like 'My bedroom is in northeast' or 'Where should I place my kitchen?'")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Bot: Namaste! Wishing you harmony and positivity 🙏")
        break
    response = vastu_advice(user_input)
    print("Bot:", response)