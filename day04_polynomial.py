import aoc

def part_1(lines):
    instructions = 0

    for x in lines:
        for nchars in range(1, len(x)+1):
            ins = x[:nchars]

            found_full_pattern = True
            while "?" in ins:
                found_full_pattern = False
                trying_next_question_mark = False
                
                for _c in ['r','o','y','g','b','v']:
                    test_ins = ins[:ins.index("?")] + _c + ins[ins.index("?") + 1:]
                    _repeat_pattern = test_ins * len(x)
                    
                    fail_question_mark_option = False
                    for i in range(len(x)):
                        if x[i] == "?":
                            continue
                        if _repeat_pattern[i] == "?":
                            continue
                        if x[i] != _repeat_pattern[i]:
                            fail_question_mark_option = True
                    
                    if not fail_question_mark_option:
                        # we'll go with this
                        ins = test_ins
                        if "?" not in ins:
                            found_full_pattern = True

                        # next question mark
                        trying_next_question_mark = True
                        break

                if trying_next_question_mark:
                    continue

                if not found_full_pattern:
                    # try increment num chars
                    break

            if not found_full_pattern:
                continue
            
            if "?" in ins:
                break

            _repeat_pattern = ins * len(x)
            fail = False
            for i in range(len(x)):
                if x[i] == "?":
                    continue
                if _repeat_pattern[i] == "?":
                    continue
                if x[i] != _repeat_pattern[i]:
                    fail = True

            if not fail:
                instructions += nchars
                break

    return instructions

def part_2(lines):
    big_barcode = "".join(lines)
    return part_1([big_barcode])

aoc.aoc_run("files/full/day04.txt", "files/example/day04_example.txt", part_1, 16)
aoc.aoc_run("files/full/day04.txt", "files/example/day04b_example.txt", part_2, 16)