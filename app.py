import os
from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)

TUTOR_INSTRUCTIONS = (
    "You are CodeSensei, a programming tutor. "
    "Explain concepts clearly in plain language, format code in Markdown blocks, "
    "and end each answer with one short practice question."
)

GEMINI_MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.8-flash",
    "gemini-4-hydrogen",
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return jsonify({"error": "GEMINI_API_KEY is missing in terminal."}), 500

    client = genai.Client(api_key=api_key)
    data = request.get_json(silent=True) or {}
    prompt = data.get("prompt", "").strip()

    if not prompt:
        return jsonify({"error": "Empty prompt"}), 400

    last_error = "No Gemini model available."
    for model_name in GEMINI_MODELS:
        try:
            res = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=TUTOR_INSTRUCTIONS
                ),
            )
            if res.text:
                return jsonify({"answer": res.text})
        except Exception as err:
            last_error = f"{model_name}: {err}"
            continue

    return jsonify({"error": last_error}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
