import spacy
nlp = spacy.load("en_core_web_sm")
LABEL_MAPPING = {
    "ORG": "organizations",
    "PERSON": "persons",
    "DATE": "dates",
    "GPE": "locations",
    "MONEY": "money"
}

def extract_entities(text):
    """
    Extract named entities from text using spaCy NER.
    
    Args:
        text (str): Input text to analyze
    
    Returns:
        dict: Dictionary with keys for each category, plus total count
    """
    if not text or not isinstance(text, str):
        return {
            "organizations": [],
            "persons": [],
            "dates": [],
            "locations": [],
            "money": [],
            "total": 0
        }

    doc = nlp(text)

    entities_by_category = {
        "organizations": set(),
        "persons": set(),
        "dates": set(),
        "locations": set(),
        "money": set()
    }
   
    for ent in doc.ents:
        if ent.label_ in LABEL_MAPPING:
            category = LABEL_MAPPING[ent.label_]
            normalized = ent.text.strip()
            entities_by_category[category].add(normalized)
    
    result = {
        "organizations": sorted(list(entities_by_category["organizations"])),
        "persons": sorted(list(entities_by_category["persons"])),
        "dates": sorted(list(entities_by_category["dates"])),
        "locations": sorted(list(entities_by_category["locations"])),
        "money": sorted(list(entities_by_category["money"])),
        "total": sum(len(entities) for entities in entities_by_category.values())
    }
    
    return result
