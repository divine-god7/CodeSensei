import os
from flask import Flask, render_template, request, jsonify
form openai import openai

app = Flask(__name__)

client = OpenAI(
    base_url="https://openrouter.ai",
    api_key=os.environ.get("OPENROUTER_API_KEY")
)

TUTOR_INSTRUCTIONS = (
    "You are CodeSensei, a programming tutor. "
    "Explain concept clearly in plain language, format code in markdown blocks, "
    "and end each answer with one short practice question."
)

@app.route("/")
def index():
    return render_template("index.html")

    @app.route("/ask", methods=["POST"])

    def ask():
        data = request.get_json(silent=true) or {}
        prompt = data.get("prompt", "").strip()

        if not prompt:
            return jsonify({"error": "Empty prompt"}), 400

            try:
                res = client.chat.completions.create(
                    model="openrouter/free",
                    messages=[
                        {"role": "system", "content": TUTOR_INSTRUCTIONS}
                        {"role": "user", "content": prompt},
                    ],
                )
                return jsonify({"answer": res.choices[0].messages.content})
                except Exception as err:
                    return jsonify({"error": str(err)}), 502

                    if __name__ "__main__":
                        app.run(host="0.0.0.0", port=5000)
                        