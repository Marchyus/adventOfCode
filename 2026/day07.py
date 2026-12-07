
from math import sqrt
from collections import defaultdict
import numpy as np

from config import get_inputs, timer

from pathlib import Path
from dataclasses import dataclass, field


# Get input data
inputs = get_inputs(__file__)




#print("coordinates: ",raw_coordinates)
                    # A is at 10606,13707
                    # B is +17,-161 from A
                    # C is -91,+60 from D
                    # E is at 10379,13888
                    # G is +0,-0 from H
                    # SHOVEL is between F and C
                    # F is at 9960,13817
                    # D is between E and B


@dataclass
class ShowelMap():
    raw_coordinates: list
    _point_to_text: dict[str, str] = field(default_factory=dict)
    all_points: dict[str, tuple] = field(default_factory=dict)

    def __post_init__(self):
        self.__raw_to_semi()
        self.__build_all_points()

    def __raw_to_semi(self):
        for single_direction in self.raw_coordinates:
            point, direction = single_direction.split("is")
            self._point_to_text[point.strip()] = direction.strip()
        print("All cords", self._point_to_text)

    def get_point(self, point) -> tuple:
        raw_text = self._point_to_text[point]

        if "at" in raw_text: # at 10606,13707
            result = ("exact",) + tuple(map(int, raw_text.removeprefix("at ").split(",")))
            return result

        if "from" in raw_text: # +17,-161 from A
            coordinate_part, reference_point = raw_text.split("from")
            coordinate_part = coordinate_part.strip()
            result = ("relative",) + tuple(map(int, coordinate_part.split(","))) + (reference_point.strip(),)
            return result

        if "between" in raw_text: # between F and C
            reference_points = raw_text.removeprefix("between").split("and")
            result = ("between",) + tuple(map(str.strip, reference_points))
            return result
        else:
            raise ValueError(f"can't be {point} does not exist")

    # builds list with all points in the map
    def __build_all_points(self):
        for point, _ in self._point_to_text.items():
            self.all_points[point] = self.get_point(point)


#########################################
#                 PART 1                #
#########################################
def part_a(raw_coordinates):
    showel_map = ShowelMap(raw_coordinates)

    #print(showel_map.get_point("A"), type(showel_map.get_point("A")))
    #print(showel_map.get_point("B"), type(showel_map.get_point("B")))
    #print(showel_map.get_point("D"), type(showel_map.get_point("D")))

    
    #showel_location = showel_map.get_point("SHOVEL")
    #print("SHOVEL location: ", showel_location)

    def get_coordinates(point):
        point_location: tuple = showel_map.get_point(point)
        if point_location[0] == "exact":
            return point_location[1], point_location[2]
        if point_location[0] == "relative":
            reference_point = point_location[3]
            reference_coordinates = get_coordinates(reference_point)
            return (reference_coordinates[0] + point_location[1], reference_coordinates[1] + point_location[2])
        if point_location[0] == "between":
            reference_point_1 = point_location[1]
            reference_point_2 = point_location[2]
            reference_coordinates_1 = get_coordinates(reference_point_1)
            reference_coordinates_2 = get_coordinates(reference_point_2)
            return ((reference_coordinates_1[0] + reference_coordinates_2[0]) // 2, (reference_coordinates_1[1] + reference_coordinates_2[1]) // 2)





    result = get_coordinates("SHOVEL")
    print(result)
    return result
    #NOTE: lucked out here, apparently real map has duplicates, like:
    #    HFFK is between GDDBH and JK
    #    HFFK is between HF and JK
    # and my mapping left only last record




## Part A execution ##
timer(func=part_a, is_test=True)(inputs['a_test'])
timer(func=part_a)(inputs['a'])



#######################
#        Part B       #
#######################
def part_b(raw_coordinates: list) -> None:

    
    @dataclass
    class ShowelMapWithMultipleMappings():
        raw_coordinates: list
        _point_to_text: dict[str, list[str]] = field(default_factory=dict)
        all_points: dict[str, list[tuple]] = field(default_factory=dict)

        def __post_init__(self):
            self.__raw_to_semi()
            self.__build_all_points()

        def __raw_to_semi(self):
            for single_direction in self.raw_coordinates:
                point, direction = single_direction.split("is")
                print("POINT", point)
                print("DIR", direction)

                self._point_to_text.setdefault(point.strip(), []).append(direction.strip())
            print("All cords", self._point_to_text)


        def get_point(self, point) -> tuple:

                directions = self._point_to_text[point]
                parsed_directions = []

                for direction in directions:                
    
                    if "at" in direction: # at 10606,13707
                        result = ("exact",) + tuple(map(int, direction.removeprefix("at ").split(",")))
                        parsed_directions.append(result)
            
                    elif "from" in direction: # +17,-161 from A
                        coordinate_part, reference_point = direction.split("from")
                        coordinate_part = coordinate_part.strip()
                        result = ("relative",) + tuple(map(int, coordinate_part.split(","))) + (reference_point.strip(),)
                        parsed_directions.append(result)
            
                    elif "between" in direction: # between F and C
                        reference_points = direction.removeprefix("between").split("and")
                        result = ("between",) + tuple(map(str.strip, reference_points))
                        parsed_directions.append(result)
                    else:
                        raise ValueError(f"can't be {point} does not exist")
                return parsed_directions


        # builds list with all points in the map
        def __build_all_points(self):
            for point, direction in self._point_to_text.items():
                #print("POINT: ", point, "DIRECTION", direction)
                self.all_points[point] = self.get_point(point)




    showel_map = ShowelMapWithMultipleMappings(raw_coordinates)
    #print("FINAL MAPPED: ", showel_map.all_points)


    for key, values in showel_map.all_points.items():
        for value in values:
            if value[1] == "X" or value[2] == "X":
                x_string: tuple = (key, ) + (value)


    print(f"GOT X: {x_string}") ## ('HF', 'between', 'WQGKGN', 'X')

    # HF = (WQGKGN + X) // 2
    # X = 2 * HF - WQGKGN


    known = {}

    for point, rules in showel_map.all_points.items():
        for rule in rules:
            if rule[0] == "exact":
                known[point] = (rule[1], rule[2])

    # while "X" not in known:
    #     before_length = len(known)

    #     for point, rules in showel_map.all_points.items():
    #         for rule in rules:
    #             if rule[0] == "relative":
    #                 if rule[3] in known:
    #                     known[point] = (known[rule[3]][0] + rule[1], known[rule[3]][1] + rule[2])
    #                     print(point, ":", known[point])
    #                 elif point in known:
    #                     known[rule[3]] = (known[point][0] - rule[1], known[point][1] - rule[2])

    #             if rule[0] == "between":
    #                 if rule[1] in known and rule[2] in known:
    #                     known[point] = ((known[rule[2]][0] + known[rule[1]][0]) // 2 , (known[rule[2]][1] + known[rule[1]][1]) // 2 )
    #                 if point in known and rule[1] in known:
    #                     known[rule[2]] = (known[point][0] * 2 - known[rule[1]][0], known[point][1] * 2 - known[rule[1]][1])
    #                 if point in known and rule[2] in known:
    #                     known[rule[1]] = (known[point][0] * 2 - known[rule[2]][0], known[point][1] * 2 - known[rule[2]][1])

    #     after_length = len(known)

    #     if after_length == before_length:
    #         print(f"goddamit. Stuck at length: {after_length}")
    #         print(f"if in knwon? HF: {'HF' in known}")
    #         print(f"if in knwon? WQGKGN: {'WQGKGN' in known}")
    #         break
    

    # NOTE: Below full on LLM guidance from here. Never ever touched numpy and I'm parched

    names_set = set()
    for point, rules in showel_map.all_points.items():
        names_set.add(point)
        for rule in rules:
            if rule[0] == "relative":
                names_set.add(rule[3])
            elif rule[0] == "between":
                names_set.add(rule[1])
                names_set.add(rule[2])

    names = list(names_set)
    idx = {name: i for i, name in enumerate(names)}
    print(idx)

    # 2. Build the equation table (A) and right-hand sides (bx, by)
    A = []
    bx = []
    by = []

    for point, rules in showel_map.all_points.items():
        for rule in rules:
            row = [0] * len(names)

            if rule[0] == "exact":
                # 1 * point = x (and y)
                row[idx[point]] = 1
                bx.append(rule[1])
                by.append(rule[2])

            elif rule[0] == "relative":
                # 1 * point - 1 * ref = dx (and dy)
                dx, dy, ref = rule[1], rule[2], rule[3]
                row[idx[point]] = 1
                row[idx[ref]] = -1
                bx.append(dx)
                by.append(dy)

            elif rule[0] == "between":
                # 2 * point - 1 * p1 - 1 * p2 = 0
                p1, p2 = rule[1], rule[2]
                row[idx[point]] = 2
                row[idx[p1]] = -1
                row[idx[p2]] = -1
                bx.append(0)
                by.append(0)

            A.append(row)

    # 3. Solve for all x and y coordinates at once
    x_coords = np.linalg.lstsq(A, bx, rcond=None)[0]
    y_coords = np.linalg.lstsq(A, by, rcond=None)[0]

    # 4. Pull out "X" and round off tiny floating-point noise
    x_val = round(x_coords[idx["X"]])
    y_val = round(y_coords[idx["X"]])
    print(f"X is at: {x_val},{y_val}")
    return (x_val, y_val)





## Part B execution ##
#timer(func=part_b, is_test=True)(inputs['b_test'])
timer(func=part_b)(inputs['a'])

