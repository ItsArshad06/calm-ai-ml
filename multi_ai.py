import ollama

print("Multi-Mode AI Ready.")
print("Type /chat or /logic to switch modes.")
print("Type exit to quit.\n")

mode = "chat"
conversation = []

def get_system_prompt(current_mode):
    if current_mode == "chat":
        return (
            "Respond naturally and casually. "
            "Keep replies 1–2 short sentences. "
            "Do not introduce yourself. "
            "Do not give disclaimers. "
            "Stay emotionally intelligent and grounded."
        )
    elif current_mode == "logic":
        return (
            "Provide structured reasoning. "
            "Give clear, logical, step-by-step answers. "
            "Be concise but analytical. "
            "No emotional tone. No self introduction."
        )

while True:
    user_input = input(f"[{mode.upper()}] You: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        break

    if user_input.lower() == "/chat":
        mode = "chat"
        print("Switched to CHAT mode.\n")
        continue

    if user_input.lower() == "/logic":
        mode = "logic"
        print("Switched to LOGIC mode.\n")
        continue

    if not user_input:
        continue

    conversation.append({"role": "user", "content": user_input})
    conversation = conversation[-10:]  # memory limit

    system_prompt = get_system_prompt(mode)

    response = ollama.chat(
        model="mistral",
        messages=[{"role": "system", "content": system_prompt}] + conversation
    )

    reply = response["message"]["content"].strip()

    print(f"AI: {reply}\n")

    conversation.append({"role": "assistant", "content": reply})