const conversation = document.querySelector("#conversation");
const messageForm = document.querySelector("#message-form");
const messageInput = document.querySelector("#message");
const sendButton = document.querySelector("#send-button");
const newChatButton = document.querySelector("#new-chat");
const statusElement = document.querySelector("#status");

const welcomeMessage =
  "Hi! I'm a simple chatbot. Try saying hello, asking how I am, asking my name, " +
  "or asking what I can do. Type 'bye' or 'exit' to finish.";

function addMessage(speaker, message) {
  const messageElement = document.createElement("p");
  messageElement.className = `message message-${speaker.toLowerCase()}`;
  messageElement.textContent = `${speaker}: ${message}`;
  conversation.append(messageElement);
  conversation.scrollTop = conversation.scrollHeight;
}

function startNewChat() {
  conversation.replaceChildren();
  addMessage("Bot", welcomeMessage);
  messageInput.disabled = false;
  sendButton.disabled = false;
  statusElement.textContent = "Say hello to start chatting.";
  messageInput.focus();
}

async function sendMessage(message) {
  sendButton.disabled = true;
  statusElement.textContent = "Chatbot is replying...";

  try {
    const response = await fetch("/api/message", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });
    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error || "The message could not be sent.");
    }

    addMessage("Bot", result.reply);
    if (result.ended) {
      messageInput.disabled = true;
      statusElement.textContent = "Conversation ended. Choose New chat to continue.";
    } else {
      sendButton.disabled = false;
      statusElement.textContent = "Chatbot is ready.";
      messageInput.focus();
    }
  } catch (error) {
    statusElement.textContent = `Unable to reach the chatbot: ${error.message}`;
    sendButton.disabled = false;
  }
}

messageForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const message = messageInput.value.trim();
  if (!message) {
    return;
  }

  addMessage("You", message);
  messageInput.value = "";
  sendMessage(message);
});

newChatButton.addEventListener("click", startNewChat);

startNewChat();
