
"""Compare min-heap ranking against full sorting."""

import random
import time

from rescue_ranking import rank_animals, score_animal


def full_sort_ranking(animals, rescue_type, top_k):
    """Select top candidates by sorting every record."""
    ranked = sorted(
        enumerate(animals),
        key=lambda pair: (
            -score_animal(pair[1], rescue_type),
            pair[0]
        )
    )

    return [
        {**animal, "rescue_score": score_animal(animal, rescue_type)}
        for _, animal in ranked[:top_k]
    ]


def run_benchmark():
    random.seed(42)

    for size in (1000, 10000, 50000):
        animals = [
            {
                "animal_id": str(i),
                "animal_type": random.choice(["Dog", "Cat"]),
                "breed": random.choice([
                    "Labrador Retriever Mix",
                    "German Shepherd",
                    ""
                ]),
                "age_upon_outcome_in_weeks": random.randint(1, 400)
            }
            for i in range(size)
        ]

        start = time.perf_counter()
        heap_results = rank_animals(animals, "WATER", 10)
        heap_time = time.perf_counter() - start

        start = time.perf_counter()
        sort_results = full_sort_ranking(animals, "WATER", 10)
        sort_time = time.perf_counter() - start

        assert heap_results == sort_results, (
            "Ranking algorithms returned different results."
        )

        print(f"\nDataset: {size:,} animals")
        print(f"Min-heap:  {heap_time:.6f} seconds")
        print(f"Full sort: {sort_time:.6f} seconds")
        print(f"Speedup:   {sort_time / heap_time:.2f}x")


if __name__ == "__main__":
    run_benchmark()
