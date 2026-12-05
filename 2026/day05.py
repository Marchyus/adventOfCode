from dataclasses import dataclass, field
import itertools
from collections import deque

from config import get_inputs, timer

# Get input data
inputs = get_inputs(__file__)

@dataclass
class FancyMath:
    value: int = 0
    max_chars: int = None
    value_limit: int = field(init=False, default=None)

    def __post_init__(self):
        if self.max_chars:
            self.value_limit = 10 ** self.max_chars

    def __validate_length(self, value: int) -> bool:
        if self.max_chars:
            return value < self.value_limit
        return True

    def apply(self, action: str):

        if action.isdigit():
            self.append(int(action))
            # eg.: 9, 99, ...

        elif action.startswith("*"):
            self.multiply(int(action.lstrip("*")))
            # eg.: *3, *99, ...

        elif action.startswith("/"):
            self.div(int(action.lstrip("/")))

        elif "->" in action:
            self.replace(action.split("->"))
            # eg.: 1->7, 8->5

        elif action == "oct":
            result = int(str(oct(self.value))[2:])
            self.value = result if self.__validate_length(result) else self.value

        elif action == "bksp":
            self.value = int(str(self.value)[:-1]) if len(str(self.value)) > 1 else 0
            # eg.: bksp1
        
    def append(self, action: int):
        result = int(str(self.value) + str(action))
        self.value = result if self.__validate_length(result) else self.value

    def multiply(self, action: int):
        result = int(self.value * int(action))
        self.value = result if self.__validate_length(result) else self.value

    def div(self, action: int):
        self.value = int(self.value // action)

    def replace(self, action: list[str]):
        result = int(str(self.value).replace(action[0], action[1]))
        self.value = result if self.__validate_length(result) else self.value


    
def all_possible_keypresses(input: list, up_to_length: int) -> list[list[str]]:
    # All keypress combos of UP to and including X:
    all_combos = []
    for i in range (1, up_to_length+1):
        all_combos += itertools.product(input, repeat=i)
    return all_combos


def sum_the_keypresses(all_keypres_combinations: list[list[str]], max_chars: int = None) -> int:

    result: set[int] = set()

    for keyppress_combo in all_keypres_combinations:
        #print (keyppress_combo)
        math = FancyMath(max_chars=max_chars)
        for keypress in keyppress_combo:
            #print(f"incoming keypress: {keypress}")
            math.apply(keypress)
            #print(math.value)
        #print(f"Final value: {math.value}")
        result.add(math.value)
    return sum(result)



#######################
#        Part A       #
#######################
def part_a(input: list) -> None:

    # All keypresses
    keypresses = input[0].replace("] [", ";").replace("[", "").replace("]", "").split(";")

    all_keypres_combinations = all_possible_keypresses(keypresses, 3)

    result = sum_the_keypresses(all_keypres_combinations)

    print(f"All combos adds up to: {result}")

    return result



## Part A execution ##
timer(func=part_a, is_test=True)(inputs['test1'])
timer(func=part_a)(inputs['input1'])



#######################
#        Part B       #
#######################
def part_b(input: list) -> None:

    keypresses = input[0].replace("] [", ";").replace("[", "").replace("]", "").split(";")
   
    #all_keypres_combinations = all_possible_keypresses(keypresses, len(keypresses))
    #result = sum_the_keypresses(all_keypres_combinations, max_chars=4)

    i = 1
    to_check: deque = deque([0])
    distinct_results: set[int] = {0}
    while to_check:
        this_number = to_check.popleft()

        for keypress in keypresses:
            math = FancyMath(value=this_number, max_chars=4)
            math.apply(keypress)

            if math.value not in distinct_results:
                distinct_results.add(math.value)
                to_check.append(math.value)

        i += 1


    #print("to_check", to_check)
    #print("distinct_results", distinct_results)
    print(f"All combos adds up to: {sum(distinct_results)}")
    return sum(distinct_results)





## Part B execution ##
timer(func=part_b, is_test=True)(inputs['test1'])
timer(func=part_b)(inputs['input1'])