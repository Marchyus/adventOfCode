from config import get_inputs, timer

# Get input data
inputs = get_inputs(__file__)

known_colors = ['r', 'o', 'y', 'g', 'b', 'v']


def validate_barcode(length: int, barcode: str) -> bool:
    instruction = ['?'] * length
    #print(f"Validating barcode: {barcode} with length: {length}")

    for index, color in enumerate(barcode):
        if color == "?":
            continue

        slot = index % length

        if instruction[slot] == "?":
            instruction[slot] = color
        elif instruction[slot] != color:
            return False
    return True


#######################
#        Part A       #
#######################
def part_a(input: list) -> None:

    total_instructions: int = 0

    for barcode in input:


        length = 1

        while length <= len(barcode):
            if validate_barcode(length, barcode):
                total_instructions += length
                break
            length += 1
        else:
            total_instructions += len(barcode)

    print(f"Total instructions: {total_instructions}")
    return total_instructions
        


## Part A execution ##
timer(func=part_a, is_test=True)(inputs['test1'])
timer(func=part_a)(inputs['input1'])




#######################
#        Part B       #
#######################
def part_b(input: list) -> None:
    
    barcode = "".join(input)

    length = 1
    
    while length <= len(barcode):
        if validate_barcode(length, barcode):
            break
        length += 1
    else:
        length += len(barcode)

    print(f"Total instructions: {length}")
    return length

## Part B execution ##
timer(func=part_b, is_test=True)(inputs['test2'])
timer(func=part_b)(inputs['input1'])

