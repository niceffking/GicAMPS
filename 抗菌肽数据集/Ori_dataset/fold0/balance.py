# coding:utf-8
import random
# pos_num = 0


with open("AMP_tr.fa") as f:
    lines = f.readlines()
pos_num = int(len(lines) / 2)

with open("NAMP_tr.fa") as f:
    lines = f.readlines()
neg_num = int(len(lines) / 2)
indexes = range(neg_num)
random.shuffle(indexes)
with open("NAMP_tr.fa", "w") as f:
    for index in indexes[:pos_num]:
        f.write(lines[index * 2] + lines[index * 2 + 1])
