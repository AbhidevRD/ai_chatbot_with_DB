async function sendMessage() {
    const input = document.getElementById("userInput");
    const message = input.value;

    const messagesDiv = document.getElementById("messages");
    messagesDiv.innerHTML += "<p><b>You:</b> " + message + "</p>";

    const response = await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: message })
    });

    const data = await response.json();

    messagesDiv.innerHTML += "<p><b>Bot:</b> " + data.response + "</p>";
    input.value = "";
}
