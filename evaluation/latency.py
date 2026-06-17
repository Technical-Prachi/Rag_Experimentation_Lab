import time

def measure_latency(retriever, query):

    start = time.time()

    retriever.invoke(query)

    end = time.time()

    return round((end - start) * 1000, 2)