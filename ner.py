import spacy

nlp = spacy.load("fr_core_news_lg")

def extract_entities(text):
    doc = nlp(text)
    return [(ent.text, ent.label_) for ent in doc.ents]