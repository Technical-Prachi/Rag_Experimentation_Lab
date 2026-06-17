def estimate_cost(
    total_tokens,
    cost_per_million
):

    return (
        total_tokens / 1_000_000
    ) * cost_per_million