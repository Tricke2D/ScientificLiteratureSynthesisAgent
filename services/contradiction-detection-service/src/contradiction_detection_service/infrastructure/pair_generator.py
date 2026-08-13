from itertools import combinations

def generate_pairs(finding_ids: list[int]) -> list[tuple[int, int]]:
    return list(combinations(finding_ids, 2))
