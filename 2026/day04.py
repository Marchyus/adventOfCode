from pathlib import Path

forest = Path("d03-input.txt").read_text().strip().splitlines()

print("Miskas: ",forest)



def find_all_the_squares(tree_one_position: tuple[int, int], forest: list[str]) -> int:

    this_line = forest[tree_one_position[0]]
    starting_tree_index = tree_one_position[1]
    next_tree_index = starting_tree_index

    squares_from_this_tree: int = 0

    while next_tree_index < len(this_line)-1:
        next_tree_index += 1
        if this_line[next_tree_index] == "#":
            second_tree_index = (tree_one_position[0], next_tree_index)
            #print("second at", second_tree_index)
            squares_from_this_tree += 1 if does_square_exist(tree_one_position, second_tree_index, forest) else 0
    return squares_from_this_tree


def does_square_exist(tree_one_position: tuple[int, int], tree_two_position: tuple[int, int], forest: list[str]):
    delta = tree_two_position[1] - tree_one_position[1]
    other_tree_line = tree_two_position[0] + delta

    if other_tree_line < len(forest):
        if forest[other_tree_line][tree_one_position[1]] == '#' and forest[other_tree_line][tree_two_position[1]] == '#':
            return True



square_count: int = 0

tree_1_pos: tuple[int, int]
tree_2_pos: tuple[int, int]


# # Regular squares
# for line in range(len(forest)):
#     for tree in range(len(forest[line])):
#         if forest[line][tree] == "#":
#             tree_1_pos = (line, tree)
#             #print(f"First tree found at {tree_1_pos}", end='; ')
#             square_count += find_all_the_squares(tree_1_pos, forest)
#         else:
#             pass

# print("\n \n \n Squares found: ", square_count)

"""
                .#...
                ....#
                .....
                #....
                ...#.
"""


def does_rotated_square_exist(tree_one_position: tuple[int, int], tree_two_position: tuple[int, int], forest: list[str]) -> bool:
    delta_h = tree_two_position[1] - tree_one_position[1]
    delta_v = tree_two_position[0] - tree_one_position[0]

    




def find_all_the_rotated_squares(tree_one_position: tuple[int, int], forest: list[str]) -> int:

    squares_from_this_tree: int = 0


    for line in range(tree_one_position[0], len(forest)):
        for tree in range(tree_one_position[1], len(forest[line])):
            if forest[line][tree] == "#":
                tree_2_pos = (line, tree)
                squares_from_this_tree += 1 if does_rotated_square_exist(tree_one_position, tree_2_pos, forest) else 0

    return squares_from_this_tree
            
            
    








# Rotated squares
for line in range(len(forest)):
    for tree in range(len(forest[line])):
        if forest[line][tree] == "#":
            tree_1_pos = (line, tree)
            print(tree_1_pos)
            square_count += find_all_the_rotated_squares(tree_1_pos, forest)




print(square_count)

