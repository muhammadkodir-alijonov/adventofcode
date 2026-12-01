#collectors
from typing import List
from collections import Counter

def read_data(path) -> list:
    with open("input.txt", "r") as f:
        ids = [int(x) for x in f.read().split()]
    return ids

def top_tree_multiply(ids) -> int:
    hashmap = Counter(ids)
    # need get least tree most common elements
    top_three = hashmap.most_common()[:-4:-1]
    return top_three[0][0] * top_three[1][0] * top_three[2][0]

ids = read_data("input.txt")
res = top_tree_multiply(ids)
print(res)