
"""Weighted rescue candidate ranking using a min-heap."""

import heapq
import math


PREFERRED_AGES = {
    "WATER": (26, 156),
    "MOUNTAIN": (26, 156),
    "DISASTER": (20, 300),
}


def score_animal(animal, rescue_type):
    """Calculate an illustrative rescue candidate score."""
    if rescue_type not in PREFERRED_AGES:
        raise ValueError("Invalid rescue category.")

    if not isinstance(animal, dict):
        raise ValueError("Animal record must be a dictionary.")

    score = 0
    age = animal.get("age_upon_outcome_in_weeks")
    animal_type = animal.get("animal_type")

    if animal_type == "Dog":
        score += 40

    try:
        age = float(age)
        if math.isfinite(age):
            minimum, maximum = PREFERRED_AGES[rescue_type]
            if minimum <= age <= maximum:
                score += 40
    except (TypeError, ValueError):
        pass

    if animal.get("breed"):
        score += 20

    return score


def rank_animals(animals, rescue_type, top_k=10):
    """Return the highest-scoring animals using a min-heap."""
    if not isinstance(top_k, int) or isinstance(top_k, bool) or top_k <= 0:
        raise ValueError("top_k must be a positive integer.")

    if rescue_type not in PREFERRED_AGES:
        raise ValueError("Invalid rescue category.")

    heap = []

    for index, animal in enumerate(animals):
        score = score_animal(animal, rescue_type)
        entry = (score, -index, index, animal)

        if len(heap) < top_k:
            heapq.heappush(heap, entry)
        elif entry[:2] > heap[0][:2]:
            heapq.heapreplace(heap, entry)

    ranked = sorted(heap, key=lambda entry: (-entry[0], entry[2]))

    return [
        {**animal, "rescue_score": score}
        for score, _, _, animal in ranked
    ]
