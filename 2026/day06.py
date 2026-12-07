from math import sqrt
from collections import defaultdict

from config import get_inputs, timer

# Get input data
inputs = get_inputs(__file__)


def grid_metadata(instruction_manual: list[str]) -> dict:

    distinct_numbers: set[int] = set()
    all_connections: dict[int, list[int]] = {}
    
    for line in instruction_manual:

        from_to_split = line.split("-")
        all_connections[int(from_to_split[0])] = [int(n) for n in from_to_split[1].split(',')]
        distinct_numbers.add(int(from_to_split[0]))
        
        for number in from_to_split[1].split(','):
            distinct_numbers.add(int(number))

    number_count = len(distinct_numbers)
    square_width = int(sqrt(number_count))
    middle_coordinates = ((square_width // 2), (square_width // 2))


    graph = defaultdict(set)

    for line in instruction_manual:
        left, right = line.split("-")
        u = int(left)
        for v in map(int, right.split(",")):
            graph[u].add(v)
            graph[v].add(u)


    return {
        "distinct_numbers": distinct_numbers,
        "number_count": number_count,
        "square_width": square_width,
        "middle_coordinates": middle_coordinates,
        "all_connections": graph
    }


def remove_incomplete_connections(distinct_numbers, all_connections):

    #print("Distinct numbers:", distinct_numbers)
    #print("all Connections:", all_connections)

    all_connections_mapped: defaultdict[int, set[int]] = defaultdict(set)

    for connection_from in all_connections.keys():
        #print("FROM", type(connection_from), connection_from)
        for connection_to in all_connections[connection_from]:
            #print("TO", type(connection_to), connection_to)
            #print(connection_from, connection_to)
            #print(connection_to, connection_from)
            all_connections_mapped[connection_from].add(tuple(sorted((connection_from, connection_to))))
            all_connections_mapped[connection_to].add(tuple(sorted((connection_to, connection_from))))

    #print("ALL MAPPED:", all_connections_mapped)

    less_than_4_removed = {}

    for a, b in all_connections_mapped.items():
        if len(b) < 4:
            pass

    thinned_list: dict = all_connections.copy()
    for a, b in all_connections.items():
        a_count = len(all_connections_mapped[a]) # A IS NUMBER WE ARE INSPECTING
        if len(all_connections_mapped[a]) == 4: # All good if it's 4
            continue 

        # remove key with a
        del thinned_list[a]
        # and remove all other mentions of a
        for i, _ in thinned_list.items():
            thinned_list[i] = [x for x in thinned_list[i] if x != a]


    #print("WHAT'S Left: ", thinned_list)

    return thinned_list
            
    

    

#######################
#        Part A       #
#######################
def part_a(input: list) -> None:
    metadata = grid_metadata(input)

    distinct_numbers = metadata["distinct_numbers"]
    all_connections = metadata["all_connections"]

    # print(distinct_numbers)
    # print(all_connections)

    i = 1 # break for now
    while len(all_connections) > 1:

        all_connections = remove_incomplete_connections(
            all_connections=all_connections, 
            distinct_numbers=distinct_numbers
            )

        #print(f"length left out: {len(all_connections)}")


    return( list(all_connections.keys())[0])


    
        


## Part A execution ##
timer(func=part_a, is_test=True)(inputs['a_test'])
timer(func=part_a)(inputs['a'])




#######################
#        Part B       #
#######################
def part_b(input: list) -> None:
    print("Part B")
    metadata = grid_metadata(input)
    all_connections = metadata["all_connections"]
    square_width = metadata["square_width"]


    # NOTE: here asked llm about what's asked from me :D

    # Find all 4 corners
    corners = []
    for number, connections in all_connections.items():
        if len(connections) > 2:
            continue
        print(number, connections) # number is my corner, connnections is what it points to
        corners.append(number)

    print("All 4 corners: ", corners)

    # build grid to be folded?
    built_grid: list[list[int]] = []
    placed = set()

    # first row? make blank:
    print(f"Square width: {square_width}")
    built_grid = [[None for _ in range(square_width)] for _ in range(square_width)]

    

    # Get ROW 1
    built_grid[0][0] = corners[0]
    placed.add(corners[0])

    # get 2nd element next to corner
    built_grid[0][1] = list(all_connections[built_grid[0][0]])[0]
    placed.add(built_grid[0][1])
    
    for column in range(2, square_width):
        previous = built_grid[0][column - 1]
        for neighboor in all_connections[previous]:
            if neighboor not in placed  and len(all_connections[neighboor]) < 4:
                built_grid[0][column] = neighboor
                placed.add(neighboor)
                break


    # GET ROW 2
    #built_grid[1][0] = list(all_connections[built_grid[0][0]])[1]
    #placed.add(built_grid[1][0])

    for row in range(1, square_width):
        for column in range(square_width):
            above = built_grid[row-1][column]
            for this_cell in all_connections[above]:
                if this_cell not in placed:
                    built_grid[row][column] = this_cell
                    placed.add(this_cell)
                    break

    


    #print("Grid built:", built_grid)
    #print("Placed: ", placed)

    def scan_for(light_id, table):
        for row_index, row in enumerate(table):
            for column_index, _ in enumerate(row):
                if table[row_index][column_index] == light_id:
                    #print("GOT!", (row_index, column_index))
                    return (row_index, column_index)


    # flip and rotate
    for _ in range(2):
        for _ in range(4):
            r1, c1 = scan_for(1, built_grid)
            r2, c2 = scan_for(2, built_grid)
            r3, c3 = scan_for(3, built_grid)

            row_shift = 47 - r1
            col_shift = 30 - c1

            if (r2 + row_shift, c2 + col_shift) == (29, 59) and (r3 + row_shift, c3 + col_shift) == (56, 35):
                scan_for_2026 = scan_for(2026, built_grid)
                print("FOUND 2026: ", scan_for_2026)
                added_shift = (scan_for_2026[0]+row_shift, scan_for_2026[1]+col_shift)
                return added_shift

            # Rotate, have not built this
            built_grid = [list(row) for row in zip(*built_grid[::-1])]
        # Flip, also have not
        built_grid = [row[::-1] for row in built_grid]






## Part B execution ##
#timer(func=part_b, is_test=True)(inputs['a_test'])
timer(func=part_b)(inputs['a'])