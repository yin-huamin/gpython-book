def gc_content(seq):
    if len(seq) == 0:
        raise ValueError("Sequence is empty")

    gc = seq.count("G") + seq.count("C")

    return gc / len(seq)


def generate_kmers(seq, k):
    if k <= 0:
        raise ValueError("k must be positive")

    return [seq[i:i + k] for i in range(len(seq) - k + 1)]


def reverse_complement(seq):
    table = str.maketrans("ACGTacgt", "TGCAtgca")
    return seq.translate(table)[::-1]
