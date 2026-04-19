import spacy

nlp = spacy.load("en_core_web_sm")

def get_wikifier_response(text, api_key=None, top_n=5):
    doc = nlp(text[:1000])
    
    entity_counts = {}
    for ent in doc.ents:
        if ent.label_ in ["PERSON", "ORG", "GPE", "LOC",
                           "WORK_OF_ART", "EVENT", "LAW",
                           "PRODUCT", "NORP", "FAC"]:
            title = ent.text.strip()
            entity_counts[title] = entity_counts.get(title, 0) + 1

    for chunk in doc.noun_chunks:
        title = chunk.text.strip()
        if len(title.split()) >= 2:
            entity_counts[title] = entity_counts.get(title, 0.5)

    sorted_entities = sorted(entity_counts.items(),
                             key=lambda x: x[1], reverse=True)

    return [{"title": t, "pageRank": s} for t, s in sorted_entities[:top_n]]