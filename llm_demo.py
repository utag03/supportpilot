from llm import ask_llm

reply = ask_llm(
    "where is my order?",
    system = "You are a polite support assistant for a shoe store.",
)
print(reply if reply else "Sorry, I'm having trouble right now.")
