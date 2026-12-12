from time import perf_counter
from statistics import median
from CRUD_Python_Module import AnimalShelter
from rescue_filters import get_rescue_query


def measure(operation, trials=5):
    times = []

    for _ in range(trials):
        start = perf_counter()
        result = operation()
        times.append(perf_counter() - start)

    return result, median(times)


def run_benchmark():
    db = AnimalShelter()

    if db.collection is None:
        print("Database connection unavailable.")
        return

    total = db.count_records({})
    print(f"Total database records: {total:,}")

    if total == 0:
        print("No records available for benchmarking.")
        return

    # Compare full retrieval against server-side pagination.
    full, full_time = measure(lambda: db.read({}))
    page, page_time = measure(
        lambda: db.read_paginated({}, page=0, page_size=500)
    )

    print("\n--- Retrieval Performance ---")
    print(f"Full retrieval: {len(full):,} records")
    print(f"Execution time: {full_time:.6f} seconds")
    print(f"Paginated retrieval: {len(page):,} records")
    print(f"Execution time: {page_time:.6f} seconds")
    print(f"Speedup: {full_time / page_time:.2f}x")

    reduction = (1 - len(page) / len(full)) * 100
    print(f"Records transferred reduction: {reduction:.2f}%")

    # Compare collection scan against compound index.
    query = get_rescue_query("WATER")
    index_name = db.create_indexes()

    scan, scan_time = measure(
        lambda: list(db.collection.find(query).hint([("$natural", 1)]))
    )

    indexed, index_time = measure(
        lambda: list(db.collection.find(query).hint(index_name))
    )

    assert {r["_id"] for r in scan} == {r["_id"] for r in indexed}

    print("\n--- Index Performance ---")
    print(f"Matching records: {len(indexed)}")
    print(f"Collection scan: {scan_time:.6f} seconds")
    print(f"Indexed query: {index_time:.6f} seconds")
    print(f"Speedup: {scan_time / index_time:.2f}x")

    # Verify aggregation results.
    breeds = db.aggregate_breeds(query)
    aggregated_count = sum(record["count"] for record in breeds)

    assert aggregated_count == len(indexed)

    print("\n--- Aggregation Verification ---")
    print(f"Breed groups: {len(breeds)}")
    print(f"Total matching animals: {aggregated_count}")
    print("Aggregation verification passed.")

    db.client.close()


if __name__ == "__main__":
    run_benchmark()
