import aoc

cols = ['r','o','y','g','b','v']

def _col_gen(curr):
        return cols[(cols.index(curr)+1) % len(cols)]

def part_1(lines):
    
    program = lines[0]
    curr_col = "r"
    step_count = 0

    for x in program:
        curr_col = _col_gen(curr_col)
        step_count += 1

        while curr_col != x:
            step_count += 1
            curr_col = _col_gen(curr_col)
        
    return step_count

def part_2(lines):
    program = [x for x in lines[0]]
    curr_col = "r"
    step_count = 0
    
    while len(program) != 0:
        longest_options = [cols[(cols.index(curr_col) - _i) % 6] for _i in range(6)]

        for option in longest_options:
            if option in program:
                st = longest_options.index(option)
                break

        for _ in range(6 - st):
            step_count += 1
            curr_col = _col_gen(curr_col)

        program.pop(program.index(option))

    return step_count   

aoc.aoc_run("files/full/day02.txt", "files/example/day02_example.txt", part_1, 16)
aoc.aoc_run("files/full/day02.txt", "files/example/day02b_example.txt", part_2, 32)