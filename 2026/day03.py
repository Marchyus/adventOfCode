from config import get_inputs, timer

# Get input data
forest = get_inputs(__file__)



def find_all_the_squares(tree_one_position: tuple[int, int], forest: list[str]) -> int:

    this_line = forest[tree_one_position[0]]
    starting_tree_index = tree_one_position[1]
    next_tree_index = starting_tree_index

    squares_from_this_tree: int = 0

    while next_tree_index < len(this_line)-1:
        next_tree_index += 1
        if this_line[next_tree_index] == "#":
            second_tree_index = (tree_one_position[0], next_tree_index)
            print("second at", second_tree_index)
            squares_from_this_tree += 1 if does_square_exist(tree_one_position, second_tree_index, forest) else 0
    return squares_from_this_tree


def does_square_exist(tree_one_position: tuple[int, int], tree_two_position: tuple[int, int], forest: list[str]):
    delta = tree_two_position[1] - tree_one_position[1]
    other_tree_line = tree_two_position[0] + delta

    if other_tree_line < len(forest):
        if forest[other_tree_line][tree_one_position[1]] == '#' and forest[other_tree_line][tree_two_position[1]] == '#':
            return True



def part_a(input: list) -> None:
    
    square_count: int = 0

    tree_1_pos: tuple[int, int]
    tree_2_pos: tuple[int, int]
    
    
    for line in range(len(forest)):
        for tree in range(len(forest[line])):
            if forest[line][tree] == "#":
                tree_1_pos = (line, tree)
                print(f"First tree found at {tree_1_pos}", end='; ')
                square_count += find_all_the_squares(tree_1_pos, forest)
            else:
                pass



print("\n \n \n Squares found: ", square_count)
        





timer(part_a, "test")(inputs['test1'])
#timer(part_a, "input")(inputs['input1'])


def part_b(input: list) -> None:
    
    print(input)




#timer(part_b, "test")(inputs['test2'])
#timer(part_b, "input")(inputs['input2'])
