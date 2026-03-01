function showThinking() {
    console.log("Showing thinking indicator...");
    const chatBox = document.getElementById("chat-box");
    
    // Remove any existing thinking indicator first
    hideThinking();
    
    const thinkingDiv = document.createElement("div");
    thinkingDiv.id = "thinking-indicator";
    thinkingDiv.className = "thinking-indicator";
    
    thinkingDiv.innerHTML = `
        <span>Thinking</span>
        <div class="dot"></div>
        <div class="dot"></div>
        <div class="dot"></div>
    `;
    chatBox.appendChild(thinkingDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
    console.log("Thinking indicator added! Element:", thinkingDiv);
}

// Remove thinking indicator
function hideThinking() {
    console.log("Hiding thinking indicator...");
    const thinking = document.getElementById("thinking-indicator");
    if (thinking) {
        thinking.remove();
        console.log("Thinking indicator removed!");
    }
}


function sendMessage() {
    console.log("sendMessage() is working!");

    const input = document.getElementById("user-input");
    const text = input.value.trim();
    if (!text) return;

    addMessage(text, "user");
    input.value = "";

    // ✅ Show thinking indicator before fetching
    showThinking();

    fetch("/api/chat/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text })
    })
    .then(response => response.json())
    .then(data => {
        hideThinking(); // ✅ Hide thinking indicator when response arrives
        addMessage(data.reply, "bot");
    })
    .catch(err => {
        hideThinking(); // ✅ Hide thinking indicator on error too
        console.error("Error:", err);
        addMessage("Error connecting to server!", "bot");
    });
}


function addMessage(text, who) {
    const chatBox = document.getElementById("chat-box");
    let div = document.createElement("div");
    div.classList.add("message", who);
    div.innerText = text;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// ✅ Send message when pressing Enter key
document.getElementById("user-input").addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        event.preventDefault(); // prevents new line
        sendMessage();
    }
});