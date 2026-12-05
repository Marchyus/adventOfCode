from collections import Counter

from config import get_inputs, timer

# Get input data
inputs = get_inputs(__file__)



def distance(current, target):
    positions = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }

    return (positions[target] - positions[current]) % 6 or 6



def part_a(input: list) -> None:

    input: str = input[0]
    #print("input: ", input)

    # distances = {
    #     "r": 1,
    #     "o": 2,
    #     "y": 3,
    #     "g": 4,
    #     "b": 5,
    #     "v": 6,
    # }

    current_waypoint = "r"
    total = 0

    for next_waypoint in input:

        # if distances[next_waypoint] <= distances[current_waypoint]:
        #     total += 6 - abs(distances[current_waypoint] - distances[next_waypoint])
        # else:
        #     total += distances[next_waypoint] - distances[current_waypoint]
        total += distance(current_waypoint, next_waypoint)
            
        current_waypoint = next_waypoint
    
    print(total)
    return total
        


timer(func=part_a, is_test=True)(inputs['test1'])
timer(func=part_a)(inputs['input1'])




def part_b(input: list) -> None:
    
    input: str = input[0]


    directions = Counter(input)

    #print(directions)

    current_waypoint = "r"
    total = 0

    while len(directions) > 0:
        print(directions)
        next_waypoint = max(directions, key= lambda color: distance(current_waypoint, color))
        print("current", current_waypoint ,"next: ", next_waypoint)

        total += distance(current_waypoint, next_waypoint)

        directions[next_waypoint] -= 1

        if directions[next_waypoint] < 1:
            del directions[next_waypoint]
        current_waypoint = next_waypoint

    print(total)
    return total




timer(func=part_b, is_test=True)(inputs['test2'])
timer(func=part_b)(inputs['input1'])