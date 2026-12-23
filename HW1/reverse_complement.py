COMPLEMENT = {
    "A": "T",
    "C": "G",
    "G": "C",
    "T": "A",
}


def reverse_complement(pattern: str) -> str:
    result = ""

    for s in pattern[::-1]:
        result += COMPLEMENT[s]

    return result