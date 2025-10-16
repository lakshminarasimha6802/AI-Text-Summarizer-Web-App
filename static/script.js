const btn = document.getElementById("summarizeBtn");
const input = document.getElementById("inputText");
const out = document.getElementById("output");

btn.onclick = async () => {
  const text = input.value.trim();
  if (!text) return alert("Please enter some text first.");
  out.innerHTML = "<em>Summarizing… please wait ⏳</em>";
  try {
    const res = await fetch("/summarize", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text })
    });
    const data = await res.json();
    out.innerHTML = data.ok
      ? `<strong>Summary:</strong><p>${data.summary}</p>`
      : `❌ Error: ${data.error}`;
  } catch {
    out.innerHTML = "⚠️ Network error.";
  }
};
