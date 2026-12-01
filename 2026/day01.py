from config import get_inputs, timer

# Get input data
inputs = get_inputs(__file__)




def part_a(input) -> None:
    tops = dict.fromkeys(set(input),0)

    for i in input:
        tops[i] += 1

    top3 = sorted(tops.items(), key = lambda x : x[1], reverse=True)

    print(int(top3[0][0]) * int(top3[1][0]) * int(top3[2][0]))
        





timer(part_a, "test")(inputs['test1'])
timer(part_a, "input")(inputs['input1'])


def part_b(input) -> None:
    lows = dict.fromkeys(set(input),0)

    for i in input:
        lows[i] += 1

    low3 = sorted(lows.items(), key = lambda x : x[1], reverse=True)

    print(int(low3[-1][0]) * int(low3[-2][0]) * int(low3[-3][0]))




timer(part_b, "test")(inputs['test1'])
timer(part_b, "input")(inputs['input1'])