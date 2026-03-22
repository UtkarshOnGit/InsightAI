const tenantId = document.currentScript.dataset.tenant;

let sessionId = localStorage.getItem("ai_session");

if (!sessionId) {
  sessionId = "session-" + Math.random().toString(36).substring(7);
  localStorage.setItem("ai_session", sessionId);
}

const input = document.getElementById("chat-input");
const messages = document.getElementById("chat-messages");

input.addEventListener("keypress", async function (e) {

  if (e.key === "Enter") {

    const question = input.value;

    messages.innerHTML += `<div>User: ${question}</div>`;

    const response = await fetch(
      "http://localhost:8000/chat/widget",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          tenant_id: tenantId,
          session_id: sessionId,
          question: question
        })
      }
    );

    const data = await response.json();

    messages.innerHTML += `<div>Bot: ${data.answer}</div>`;

    input.value = "";
  }
});