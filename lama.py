import ollama
def generate_empathic_response(user_input):
    #prompt engginging here im  Defineng  system prompt for empathy 
    system_prompt = (
        "You are a compassionate and empathetic mental health support assistant. "
        "Whenever a user tells you something about their feelings or struggles, "
        "respond with kindness, encouragement, and emotional support. "
        "Use natural, human-like language. Keep it brief, warm, and understanding.")
    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
    )

    reply = response['message']['content']
    return reply
if __name__ == "__main__":
    print("🤖 EmpathyBot (type 'exit' to quit)")
    while True:
        user_text = input("User: ")
        if user_text.lower() in ["exit", "quit"]:
            print("Bot: Take care! 💙")
            break
        bot_reply = generate_empathic_response(user_text)
        print("Bot:", bot_reply)
