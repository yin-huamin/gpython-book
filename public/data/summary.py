from bioseq.parsers import read_fasta


def count_sequences(path):
    count = 0

    for seq_id, seq in read_fasta(path):
        count += 1

    return count


print(
    count_sequences("assembly.fa")
)
