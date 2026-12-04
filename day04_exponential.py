import aoc

def part_1(lines):
    instructions = 0

    def _create_patterns(ins):
        out = []
        for x in ins:

            if "?" in x:
                _sub_out = []
                for y in ['r','o','y','g','b','v']:
                    _sub_out.append(x[:x.index("?")] + y + x[x.index("?") + 1:])
                out.extend(_create_patterns(_sub_out))
            else:
                out.append(x)

        return out


    for x in lines:
        for nchars in range(1, len(x)+1):
            ins = x[:nchars]

            patterns = _create_patterns([ins])

            found = False

            for pattern in patterns:
                repeating = pattern * len(x)
                _sub_found = True
                for i in range(len(x)):
                    if x[i] == "?":
                        continue
                    else:
                        if x[i] != repeating[i]:
                            _sub_found = False
                
                if _sub_found:
                    found = True
                    break

            if found:
                instructions += nchars
                break

    return instructions

def part_2(lines):
    big_barcode = "".join(lines)
    return part_1([big_barcode])

aoc.aoc_run("files/full/day04.txt", "files/example/day04_example.txt", part_1, 16)
aoc.aoc_run("files/full/day04.txt", "files/example/day04b_example.txt", part_2, 16)