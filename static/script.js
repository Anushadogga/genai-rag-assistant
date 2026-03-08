const sessionId = crypto.randomUUID();

async function sendMessage() {

    const input = document.getElementById("message");
    const chatbox = document.getElementById("chatbox");

    const message = input.value.trim();
    if (!message) return;

    const userMsg = document.createElement("p");
    userMsg.textContent = "You: " + message;
    chatbox.appendChild(userMsg);

    input.value = "";

    try {

        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                sessionId: sessionId,
                message: message
            })
        });

        const data = await response.json();

        const assistantMsg = document.createElement("p");

        if (data.reply) {
            assistantMsg.textContent = "Assistant: " + data.reply;
        } else if (data.error) {
            assistantMsg.textContent = "Assistant Error: " + data.error;
        } else {
            assistantMsg.textContent = "Assistant: No response.";
        }

        chatbox.appendChild(assistantMsg);

    } catch (err) {

        const errorMsg = document.createElement("p");
        errorMsg.textContent = "Assistant: Server error.";
        chatbox.appendChild(errorMsg);

        console.error(err);
    }

    chatbox.scrollTop = chatbox.scrollHeight;
}