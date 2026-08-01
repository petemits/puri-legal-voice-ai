from flask import Flask, request, jsonify
from nlp.entity_extractor import extract_entities
from intake.intake_writer import save_intake

app = Flask(__name__)
context = {}

@app.route("/process", methods=["POST"])
def process():
    text = request.json["text"]
    entities = extract_entities(text)

    for k, v in entities.items():
        context.setdefault(k, []).extend(v)

    save_intake(context)
    return jsonify({"reply": "I understand. Please continue."})

app.run(port=5000)
