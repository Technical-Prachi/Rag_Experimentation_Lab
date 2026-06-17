def calculate_recall(results):

    found = 0

    for item in results:

        if item:
            found += 1

    return round(
        (found / len(results)) * 100,
        2
    )