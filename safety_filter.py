def check_crisis(text):
    crisis_keywords = [
        "suicide", "kill myself", "end my life",
        "self harm", "die", "hopeless"
    ]

    for word in crisis_keywords:
        if word in text.lower():
            return True
    return False


def crisis_response():
    return (
        "I'm really sorry you're feeling this much pain. "
        "You are not alone. Please consider reaching out to a trusted person or a mental health professional.\n\n"
        "If you are in immediate danger, contact your local emergency number or a suicide prevention helpline."
    )
