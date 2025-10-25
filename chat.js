async function sendQuestion() {
  const input = document.getElementById("userInput").value;
  const chatBox = document.getElementById("chatBox");

  chatBox.innerHTML += `<p><strong>You:</strong> ${input}</p>`;

  const res = await fetch("http://127.0.0.1:8000/ask", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question: input }),
  });

  const data = await res.json();
  chatBox.innerHTML += `<p><strong>AI:</strong> ${data.response}</p>`;

  document.getElementById("userInput").value = "";
}
