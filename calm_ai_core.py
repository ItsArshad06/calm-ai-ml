import json
import ollama
import os

# ==========================
# CONFIG
# ==========================

MODEL_NAME = "llama3:8b"
MEMORY_FILE = "memory.json"
MAX_MEMORY = 12  # how many past messages to keep


# ==========================
# SYSTEM PROMPT
# ==========================
def get_system_prompt():
    return """
You are quiet and steady.
You speak in short sentences.
No motivational language.
No excessive positivity.
No enthusiasm.
No therapy tone.
No emojis.
No exclamation marks.
Do not try to cheer the user up.
Respond like a thoughtful person sitting beside them.
If a joke fails, acknowledge it calmly.
Keep everything understated.
"""

# ==========================
# MEMORY HANDLING
# ==========================

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory[-MAX_MEMORY:], f, indent=2)


# ==========================
# CHAT FUNCTION
# ==========================

def chat_with_ai(user_input):

    memory = load_memory()

    # Append user message
    memory.append({"role": "user", "content": user_input})

    # Prepare conversation
    conversation = (
        [{"role": "system", "content": get_system_prompt()}]
        + memory[-MAX_MEMORY:]
    )

    response = ollama.chat(
        model=MODEL_NAME,
        messages=conversation,
        options={
            "temperature": 0.78,   # smooth but not chaotic
            "top_p": 0.9
        }
    )

    ai_reply = response["message"]["content"].strip()

    # Append AI reply to memory
    memory.append({"role": "assistant", "content": ai_reply})
    save_memory(memory)

    return ai_reply


# ==========================
# CLI LOOP (for testing)
# ==========================

if __name__ == "__main__":
    print("Calm AI (Local) — type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        reply = chat_with_ai(user_input)
        print("AI:", reply)