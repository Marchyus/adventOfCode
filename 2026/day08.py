from config import get_inputs, timer

# Get input data
inputs = get_inputs(__file__)



#######################
#        Part A       #
#######################
def part_a(input: list[str]) -> None:
    
    seed: str = input[0].removeprefix("Seed: ")
    pass_start: int = int(input[1].removeprefix("Password start: "))
    pass_length: int = int(input[2].removeprefix("Password length: "))

    def seed_password(seed: str, pass_start: str, pass_length: str, step: int) -> str:

        print("---------")
        print("seed", seed)
        print("step", step)
        print("stringy", seed[step-1:step-1+step])
        print("reversed", seed[step-1:step-1+step][::-1])

        seed = seed + ''.join(seed[step-1:step-1+step][::-1])
        print(seed)

        if len(seed) >= pass_start + pass_length:
            return(seed[pass_start-1:pass_start - 1 + pass_length])
        else:
            return seed_password(seed, pass_start, pass_length, step+1)


    password: str = seed_password(seed, pass_start, pass_length, 1)
    print("PASSWORD:", password)
        


## Part A execution ##
#timer(func=part_a, is_test=True)(inputs['a_test'])
#timer(func=part_a)(inputs['a'])



#######################
#        Part B       #
#######################
def part_b(input: list) -> None:
    
    seed: str = input[0].removeprefix("Seed: ")
    pass_start: int = int(input[1].removeprefix("Password start: ")) + 100000000000000
    pass_length: int = int(input[2].removeprefix("Password length: "))
    string_length = pass_start + pass_length

    # find out how many steps we need
    steps_needed: int = 1
    seed_length: int = len(seed)

    while seed_length < string_length:
        seed_length += steps_needed
        steps_needed += 1

    print(f"Steps needed to complete: {steps_needed}")


    


    # def seed_password(seed: str, pass_start: str, pass_length: str, step: int) -> str:

    #     print("step", step)

    #     seed = seed + ''.join(seed[step-1:step-1+step][::-1])
    

    #     if len(seed) >= pass_start + pass_length:
    #         return(seed[pass_start-1:pass_start - 1 + pass_length])
    #     else:
    #         return seed_password(seed, pass_start, pass_length, step+1)


    # password: str = seed_password(seed, pass_start, pass_length, 1)
    # print("PASSWORD:", password)



## Part B execution ##
timer(func=part_b, is_test=True)(inputs['a_test'])
#timer(func=part_b)(inputs['a'])