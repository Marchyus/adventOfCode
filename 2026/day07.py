from pathlib import Path
from dataclasses import dataclass, field

raw_coordinates = Path("d07-input.txt").read_text().strip().splitlines()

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






    #print(get_coordinates("SHOVEL"))
    #NOTE: lucked out here, apparently real map has duplicates, like:
    # HFFK is between GDDBH and JK
    # HFFK is between HF and JK
    # and my mapping leaves only last record


#part_a(raw_coordinates)









#########################################
#                 PART 2                #
#########################################


@dataclass
class ShowelMapWithDuplicates():
    raw_coordinates: list
    _point_to_text: dict[str, list[str]] = field(default_factory=dict)
    all_points: dict[str, list[tuple]] = field(default_factory=dict)

    def __post_init__(self):
        self.__raw_to_semi()
        #self.__build_all_points()

    def __raw_to_semi(self):
        for single_direction in self.raw_coordinates:
            point, direction = single_direction.split("is")
            self._point_to_text.setdefault(point.strip(), []).append(direction.strip())
        print("All cords", self._point_to_text)

    def get_point(self, point) -> list[tuple]:
        results = []
        for i in range(len(self._point_to_text[point])):
            raw_text = self._point_to_text[point][i]

            if "at" in raw_text: # at 10606,13707
                result = ("exact",) + tuple(map(int, raw_text.removeprefix("at ").split(",")))
                results.append(result)

            if "from" in raw_text: # +17,-161 from A
                coordinate_part, reference_point = raw_text.split("from")
                coordinate_part = coordinate_part.strip()
                result = ("relative",) + tuple(map(int, coordinate_part.split(","))) + (reference_point.strip(),)
                results.append(result)

            if "between" in raw_text: # between F and C
                reference_points = raw_text.removeprefix("between").split("and")
                result = ("between",) + tuple(map(str.strip, reference_points))
                results.append(result)
            else:
                raise ValueError(f"can't be {point} does not exist")
        return results

    # builds list with all points in the map
    def __build_all_points(self):
        for point, _ in self._point_to_text.items():
            self.all_points.setdefault(point, []).append(self.get_point(point))




showel_map = ShowelMapWithDuplicates(raw_coordinates)
