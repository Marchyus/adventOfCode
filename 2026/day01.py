from config import get_inputs, timer

# Get input data
inputs = get_inputs(__file__)




def part_a(input) -> None:
    tops = dict.fromkeys(set(input),0)

    for i in input:
        tops[i] += 1

    top3 = sorted(tops.items(), key = lambda x : x[1], reverse=True)

    result = int(top3[0][0]) * int(top3[1][0]) * int(top3[2][0])
    print(result)
    return result
        





timer(func=part_a, is_test=True)(inputs['test1'])
timer(func=part_a)(inputs['input1'])


def part_b(input) -> None:
    lows = dict.fromkeys(set(input),0)

    for i in input:
        lows[i] += 1

    low3 = sorted(lows.items(), key = lambda x : x[1], reverse=True)

    result = int(low3[-1][0]) * int(low3[-2][0]) * int(low3[-3][0])
    print(result)
    return result   




timer(part_b, is_test=True)(inputs['test1'])
timer(part_b)(inputs['input1'])