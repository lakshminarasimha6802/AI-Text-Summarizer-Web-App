from flask import Flask, render_template, request, jsonify
from transformers import pipeline

app = Flask(__name__)

# Load once at startup
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/summarize", methods=["POST"])
def summarize_text():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    if not text:
        return jsonify({"ok": False, "error": "No text provided"}), 400
    try:
        summary = summarizer(text, max_length=150, min_length=30, do_sample=False)[0]["summary_text"]
        return jsonify({"ok": True, "summary": summary})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
