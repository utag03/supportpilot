from llm import chat_llm

SYSTEM = (
    "You are a polite support assistant for a shoe store. "
    "Reply in plain text with no Markdown. Keep replies short."
)
history = []

print("SupportPilot chat. Type 'quit' to exit.")
while True:
    user_text = input("You: ").strip()
    if user_text.lower() == "quit":
        break
    if user_text == "":
        continue

    history.append({"role": "user", "text": user_text})
    reply = chat_llm(history, SYSTEM)

    if reply is None:
        print("Bot: Sorry, I'm having trouble right now.")
        history.pop()
        continue

    history.append({"role": "model", "text": reply})
    print("Bot:", reply)