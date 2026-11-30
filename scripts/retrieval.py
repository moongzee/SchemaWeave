def reciprocal_rank_fusion(rankings, k=60):
    if k <= 0:
        raise ValueError('k must be positive')
    scores = {}
    for ranking in rankings:
        seen = set()
        for rank, item in enumerate(ranking, 1):
            if item in seen:
                continue
            seen.add(item)
            scores[item] = scores.get(item, 0.0) + 1/(k+rank)
    return sorted(scores, key=lambda item: (-scores[item], item))

def eligible(product, constraints):
    return all(key in product and product[key] is not None and product[key] == value
               for key, value in constraints.items())
