import spacy
nlp = spacy.load("en_core_web_sm")

def extract_entities(text):
    doc = nlp(text)
    return {
        "nouns": [t.text for t in doc if t.pos_ == "NOUN"],
        "subjects": [t.text for t in doc if t.dep_ == "nsubj"]
    }
