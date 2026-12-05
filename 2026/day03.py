from config import get_inputs, timer

# Get input data
inputs = get_inputs(__file__)



def find_all_the_squares(tree_one_position: tuple[int, int], forest: list[str]) -> int:

    t1_row, t1_col = tree_one_position

    this_line = forest[t1_row]
    next_tree_index = t1_col

    squares: int = 0

    while next_tree_index < len(this_line)-1:
        next_tree_index += 1
        if this_line[next_tree_index] == "#":
            three_two_position = (t1_row, next_tree_index)
            squares += 1 if does_square_exist(tree_one_position, three_two_position, forest) else 0
    return squares


def does_square_exist(tree_one_position: tuple[int, int], tree_two_position: tuple[int, int], forest: list[str]):
    delta = tree_two_position[1] - tree_one_position[1]
    other_tree_line = tree_two_position[0] + delta

    if other_tree_line < len(forest):
        if forest[other_tree_line][tree_one_position[1]] == '#' and forest[other_tree_line][tree_two_position[1]] == '#':
            return True


#######################
#        Part A       #
#######################
def part_a(forest: list) -> int:
    
    square_count: int = 0

    tree_1_pos: tuple[int, int]
    
    
    for line_idx, line in enumerate(forest):
        for tree_idx, tree in enumerate(line):
            if tree == "#":
                tree_1_pos = (line_idx, tree_idx)
                #print(f"First tree found at {tree_1_pos}", end='; ')
                square_count += find_all_the_squares(tree_1_pos, forest)
            else:
                pass



    print(f"{square_count} squares")
    return square_count
    


timer(func=part_a, is_test=True)(inputs['test1'])
timer(func=part_a)(inputs['input1'])



#                        .#...   0,1    delta_v: 1, delta_h: 3
#                        ....#   1,4
#                        .....
#                        #....   4,0
#                        ...#.   4,4


def is_it_any_rotation_square(tree_one_position: tuple[int, int], tree_two_position: tuple[int, int], forest: list[str]) -> bool:
    delta_v = tree_two_position[0] - tree_one_position[0]
    delta_h = tree_two_position[1] - tree_one_position[1]

    if delta_h <= 0:
        return False

    must_be_tree_3 = (tree_two_position[0] + delta_h, tree_two_position[1] - delta_v)
    must_be_tree_4 = (tree_one_position[0] + delta_h, tree_one_position[1] - delta_v)

    #print(f"delta_v: {delta_v}, delta_h: {delta_h}")

    if must_be_tree_3[0] < len(forest) and must_be_tree_3[1] >= 0 and must_be_tree_4[0] < len(forest) and must_be_tree_4[1] >= 0:
        if forest[must_be_tree_3[0]][must_be_tree_3[1]] == '#' and forest[must_be_tree_4[0]][must_be_tree_4[1]] == '#':
            #print(f"Found square with trees at {tree_one_position}, {tree_two_position}, {must_be_tree_3}, {must_be_tree_4}")
            return True





def find_all_rotated_squares(tree_one_position: tuple[int, int], forest: list[str]) -> int:

    squares_from_this_tree: int = 0

    # is tree last column in the row?
    last_col: bool = tree_one_position[1] == len(forest[tree_one_position[0]]) - 1

    starting_row = tree_one_position[0] if not last_col else tree_one_position[0] + 1
    starting_col = tree_one_position[1] + 1 if not last_col else 0

    for row in range(starting_row, len(forest)):
        for col in range(starting_col, len(forest[row])):
            if forest[row][col] == "#":
                tree_two_position = (row, col)
                if is_it_any_rotation_square(tree_one_position, tree_two_position, forest):
                    squares_from_this_tree += 1
        starting_col = 0  # Reset starting column after the first row

    return squares_from_this_tree



#######################
#        Part B       #
#######################
def part_b(forest: list) -> int:
    #print(forest)


    square_count: int = 0

    tree_1_pos: tuple[int, int]


    for line in range(len(forest)):
        for tree in range(len(forest[line])):
            if forest[line][tree] == "#":
                tree_1_pos = (line, tree)
                #print(f"First tree found at {tree_1_pos}")
                square_count += find_all_rotated_squares(tree_1_pos, forest)


    print(f"{square_count} squares")
    return square_count

timer(func=part_b, is_test=True)(inputs['test2'])
timer(func=part_b)(inputs['input1'])

