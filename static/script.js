async function sendMessage() {
    const input = document.getElementById("userInput");
    const chat = document.getElementById("chat");

    const userText = input.value;
    if (!userText) return;

    chat.innerHTML += `<div class="user">${userText}</div>`;
    input.value = "";

    const response = await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: userText })
    });

    const data = await response.json();

    if (data.reply) {
        chat.innerHTML += `<div class="bot">${data.reply}</div>`;
    } else {
        chat.innerHTML += `<div class="error">Error talking to AI</div>`;
    }

    chat.scrollTop = chat.scrollHeight;
}
