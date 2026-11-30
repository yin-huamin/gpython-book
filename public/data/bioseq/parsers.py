def read_fasta(path):
    seq_id = None
    chunks = []

    with open(path) as handle:
        for line in handle:
            line = line.rstrip("\n")

            if line.startswith(">"):
                if seq_id is not None:
                    yield seq_id, "".join(chunks)

                seq_id = line[1:].split()[0]
                chunks = []

            elif line:
                chunks.append(line.strip())

    if seq_id is not None:
        yield seq_id, "".join(chunks)
