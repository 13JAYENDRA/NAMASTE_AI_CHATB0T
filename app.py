from openai import OpenAI

# Initialize client with your API key
client = OpenAI(api_key="sk-phi
def generate_empathic_response(user_input):
    messages = [
        {"role": "system", "content": (
            "You are a compassionate and empathetic mental health support assistant. "
            "Whenever a user tells you something about their feelings or struggles, "
            "respond with kindness, encouragement, and emotional support. "
            "Use natural, human-like language. Keep it brief, warm, and understanding."
        )},
        {"role": "user", "content": user_input}
    ]

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages,
        temperature=0.85,
        max_tokens=150
    )

    reply = response.choices[0].message.content
    return reply


# Example usage (chat loop)
if __name__ == "__main__":
    while True:
        user_text = input("User: ")
        if user_text.lower() in ["exit", "quit"]:
            print("Bot: Take care! 💙")
            break
        bot_reply = generate_empathic_response(user_text)
        print("Bot:", bot_reply)
