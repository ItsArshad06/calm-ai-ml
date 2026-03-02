const input = document.getElementById("input");
const button = document.getElementById("send");
const messages = document.getElementById("messages");

button.addEventListener("click", async () => {
    const text = input.value.trim();
    if (!text) return;

    addMessage("You: " + text);

    input.value = "";

    const response = await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text })
    });

    const data = await response.json();

    addMessage("Calm AI: " + data.reply);
});

function addMessage(text) {
    const msg = document.createElement("p");
    msg.textContent = text;
    msg.style.color = "white";
    messages.appendChild(msg);
}