def calculate_accuracy(results):

    correct = 0

    for item in results:

        if item:
            correct += 1

    return round(
        (correct / len(results)) * 100,
        2
    )