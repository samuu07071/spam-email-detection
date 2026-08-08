# Spam Email Detection - Basic Project

def check_email(message):
    spam_words = [
        "win", "winner", "free", "prize",
        "offer", "urgent", "click", "money"
    ]

    message = message.lower()

    for word in spam_words:
        if word in message:
            return "SPAM"

    return "NOT SPAM"


email = input("Enter your email message: ")

result = check_email(email)

print("Result:", result)