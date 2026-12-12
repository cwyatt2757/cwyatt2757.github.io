
"""Reusable rescue-category filters for Grazioso Salvare."""

RESCUE_FILTERS = {
    "WATER": {
        "animal_type": "Dog",
        "breed": {"$in": [
            "Labrador Retriever Mix",
            "Chesapeake Bay Retriever",
            "Newfoundland"
        ]},
        "sex_upon_outcome": "Intact Female",
        "age_upon_outcome_in_weeks": {
            "$gte": 26, "$lte": 156
        }
    },
    "MOUNTAIN": {
        "animal_type": "Dog",
        "breed": {"$in": [
            "German Shepherd",
            "Alaskan Malamute",
            "Old English Sheepdog",
            "Siberian Husky",
            "Rottweiler"
        ]},
        "sex_upon_outcome": "Intact Male",
        "age_upon_outcome_in_weeks": {
            "$gte": 26, "$lte": 156
        }
    },
    "DISASTER": {
        "animal_type": "Dog",
        "breed": {"$in": [
            "Doberman Pinscher",
            "German Shepherd",
            "Golden Retriever",
            "Bloodhound",
            "Rottweiler"
        ]},
        "sex_upon_outcome": "Intact Male",
        "age_upon_outcome_in_weeks": {
            "$gte": 20, "$lte": 300
        }
    }
}


def get_rescue_query(category):
    """Return the MongoDB query for a rescue category."""
    if category == "RESET":
        return {}

    if category not in RESCUE_FILTERS:
        raise ValueError(
            f"Unknown rescue category: {category}"
        )

    return RESCUE_FILTERS[category]
