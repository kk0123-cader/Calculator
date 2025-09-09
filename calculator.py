
import ollama

MODEL_NAME = "gemma3:1b"
messages = []
print("Chatbot is running! (type 'quit' to exit)")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit"]:
        print("Chatbot: Goodbye!")
        break
    messages.append({"role": "user", "content": user_input})
    response = ollama.chat(model=MODEL_NAME, messages=messages)
    bot_reply = response["message"]["content"]
    print("Chatbot:", bot_reply)
    messages.append({"role": "assistant", "content": bot_reply})