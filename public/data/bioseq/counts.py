from collections import Counter


def kmer_counts(seq, k):
    return Counter(seq[i:i + k] for i in range(len(seq) - k + 1))
