# coding:utf-8

# coding:utf-8


def create_tsv(pos_f, neg_f, out_f, gap_length):
    out_lines = []
    with open(pos_f) as f:
        lines = f.readlines()
        for line in lines:
            if line[0] != ">":
                line = line.lower()
                length = len(line.strip())
                seq = ""
                for i in range(gap_length, length, gap_length):
                    seq += line[i - gap_length: i] + " "
                seq += line[i:]
                out_lines.append("train\t1\t\t" + seq)

    with open(neg_f) as f:
        lines = f.readlines()
        for line in lines:
            if line[0] != ">":
                line = line.lower()
                length = len(line.strip())
                seq = ""
                for i in range(gap_length, length, gap_length):
                    seq += line[i - gap_length: i] + " "
                seq += line[i:]
                out_lines.append("train\t0\t\t" + seq)

    with open(out_f, "w") as f:
        for line in out_lines:
            f.write(line)


for data_name in ["AMPScan", "Bi-LSTM", "iAMP", "MAMP"]:
    for s in ["te", "tr"]:
        for kmer in range(1, 5):
            create_tsv("Balanced_dataset/" + data_name + "/AMP_" + s + ".fa",
                       "Balanced_dataset/" + data_name + "/NAMP_" + s +".fa",
                       str(kmer) + "kmer_tsv_data/" + data_name + "/sorted_" + s + ".tsv", kmer)
