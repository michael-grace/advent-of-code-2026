import aoc

def _make_collection_and_freqs(lines):
    coll = dict()

    for l in lines:
        x = int(l)
        if x in coll:
            coll[x] += 1
        else:
            coll[x] = 1

    vals = list(coll.values())
    vals.sort()

    return coll, vals

def part_1(lines):
    coll, vals = _make_collection_and_freqs(lines)

    total = 1
    for k,v in coll.items():
        if v in vals[-3:]:
            total *= k

    return total

def part_2(lines):
    coll, vals = _make_collection_and_freqs(lines)

    total = 1
    for k,v in coll.items():
        if v in vals[:3]:
            total *= k

    return total

aoc.aoc_run("files/full/day01.txt", "files/example/day01_example.txt", part_1, 186276)
aoc.aoc_run("files/full/day01.txt", "files/example/day01_example.txt", part_2, 193050)