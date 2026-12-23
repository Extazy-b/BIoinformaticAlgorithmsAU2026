from collections.abc import Generator

COMPLEMENT = {
    "A": "T",
    "C": "G",
    "G": "C",
    "T": "A",
}

ALPHABET = {"A", "C", "G", "T"}


def reverse_complement(pattern: str) -> str:
    result = ""

    for s in pattern[::-1]:
        result += COMPLEMENT[s]

    return result


def hamming_distance(first: str, second: str) -> int:
    distance = 0
    for s1, s2 in zip(first, second):
        if s1 != s2:
            distance += 1
    return distance


def get_nucleus(line: str, ind: int) -> Generator[str]:
    for let in ALPHABET - {line[ind]}:
        yield line[:ind] + let + line[ind + 1 :]


def neighbors(line: str, deep: int, ind: int = 0) -> Generator[str, None, int]:
    count = 0
    if deep > 0:
        for i in range(ind, len(line)):
            nucled = get_nucleus(line, i)
            count += len(ALPHABET)
            for newline in nucled:
                yield newline
                count += yield from neighbors(newline, deep - 1, i + 1)
    yield line
    return count