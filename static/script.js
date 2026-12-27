
// Send chatbot message
function sendMessage(message = null) {

    let input = document.getElementById("user-input");

    if (message === null) {
        message = input.value.trim();
    }

    if (message === "") {
        return;
    }

    let chatBox = document.getElementById("chat-box");

    // Display user message
    let userDiv = document.createElement("div");
    userDiv.className = "user-message";
    userDiv.textContent = message;

    chatBox.appendChild(userDiv);

    input.value = "";
    chatBox.scrollTop = chatBox.scrollHeight;

    // Send message to Flask
    fetch("/get_response", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message: message
        })
    })

    .then(response => {

        if (!response.ok) {
            throw new Error("Server error");
        }

        return response.json();

    })

    .then(data => {

        // Display bot response
        let botDiv = document.createElement("div");
        botDiv.className = "bot-message";
        botDiv.textContent = data.response;

        chatBox.appendChild(botDiv);
        chatBox.scrollTop = chatBox.scrollHeight;

    })

    .catch(error => {

        console.error("Error:", error);

        let errorDiv = document.createElement("div");
        errorDiv.className = "bot-message";
        errorDiv.textContent = "Unable to connect. Please try again.";

        chatBox.appendChild(errorDiv);
        chatBox.scrollTop = chatBox.scrollHeight;

    });
}


// Quick button messages
function quickMessage(message) {
    sendMessage(message);
}


// Send message using Enter key
document.getElementById("user-input").addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        sendMessage();
    }

});
