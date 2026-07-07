import spacy

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Mapping of spaCy labels to our 5 categories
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
    
    # Process text with spaCy
    doc = nlp(text)
    
    # Initialize result categories
    entities_by_category = {
        "organizations": set(),
        "persons": set(),
        "dates": set(),
        "locations": set(),
        "money": set()
    }
    
    # Extract entities and categorize
    for ent in doc.ents:
        if ent.label_ in LABEL_MAPPING:
            category = LABEL_MAPPING[ent.label_]
            # Normalize: strip whitespace and convert to lowercase for deduplication
            normalized = ent.text.strip()
            entities_by_category[category].add(normalized)
    
    # Convert sets to sorted lists and calculate total
    result = {
        "organizations": sorted(list(entities_by_category["organizations"])),
        "persons": sorted(list(entities_by_category["persons"])),
        "dates": sorted(list(entities_by_category["dates"])),
        "locations": sorted(list(entities_by_category["locations"])),
        "money": sorted(list(entities_by_category["money"])),
        "total": sum(len(entities) for entities in entities_by_category.values())
    }
    
    return result
