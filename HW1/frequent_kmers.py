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


def get_slices(text: str, k: int) -> Generator[str, None, None]:
    for i in range(len(text) - k + 1):
        yield text[i : i + k]


def frequent_words_with_mismatches_and_reverse_complements(
    text: str, k: int, d: int
) -> set[str]:
    kmer_to_count = {}
    count_to_kmer = {}
    count_max = 0

    for slice in get_slices(text, k):
        for kmer in neighbors(slice, d):  # O(a^nH(d))
            if not (kmer in kmer_to_count):  # O(1)
                kmer_to_count[kmer] = 0  # O(1)

            old_count = kmer_to_count[kmer]

            kmer_to_count[kmer] += 1  # O(1)
            if hamming_distance(kmer, reverse_complement(slice)) <= d:  # O(k)
                kmer_to_count[kmer] += 1  # O(1)

            count = kmer_to_count[kmer]  # O(1)

            if not (count in count_to_kmer):  # O(1)
                count_to_kmer[count] = set()  # O(1)

            count_to_kmer[count].add(kmer)  # O(1)

            if old_count != 0:
                count_to_kmer[old_count].remove(kmer)  # O(1)

            count_max = max(count_max, count)

    return count_to_kmer[count_max]
