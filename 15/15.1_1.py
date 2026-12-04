class Vector2:
    def __init__(self):
        self.x = 0
        self.y = 0
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
        return str((self.x, self.y))
    def __add__(self, other):
        return Vector2(self.x + other.x, self.y + other.y)
    def get_coords(self):
        return (self.x, self.y)

class Warehouse:
    def __init__(self, wmap):
        self.wmap = wmap
        self.height = len(wmap)
        self.width = len(wmap[0])
    def __getitem__(self, key: Vector2):
        if self.check_index(key):
            return self.wmap[key.y][key.x]
        else:
            raise IndexError("Invalid index!")
    def __str__(self):
        return "\n".join(["".join(line) for line in self.wmap])
    def check_index(self, ind: Vector2):
        return ind.x >= 0 and ind.x < self.width and ind.y >= 0 and ind.y < self.height
    def modify_val(self, ind: Vector2, new_val):
        self.wmap[ind.y][ind.x] = new_val
    def move_box(self, start: Vector2, end: Vector2):
        self.modify_val(start, ".")
        self.modify_val(end, "O")
    def try_move_box_rec(self, start: Vector2, dir: Vector2):
        if self[start + dir] == ".":
            self.move_box(start, start + dir)
            return True
        if self[start + dir] == "O" and self.try_move_box_rec(start + dir, dir):
            self.move_box(start, start + dir)
            return True
        return False
    def move_robot(self, start: Vector2, end: Vector2):
        self.modify_val(start, ".")
        self.modify_val(end, "@")
    def try_move_robot_rec(self, start: Vector2, dir: Vector2):
        if self[start + dir] == ".":
            self.move_robot(start, start + dir)
            return True
        if self[start + dir] == "O" and self.try_move_box_rec(start + dir, dir):
            self.move_robot(start, start + dir)
            return True
        return False
    def get_gps_sum(self):
        gps_sum = 0
        for row_ind, row in enumerate(self.wmap):
            for col_ind, val in enumerate(row):
                if val == "O":
                    gps_sum += 100 * row_ind + col_ind
        return gps_sum


with open("15.txt", "r") as input_file:
    input_data = [l.strip() for l in input_file.readlines()]

moves_dict = {"<": Vector2(-1, 0), ">": Vector2(1, 0), "^": Vector2(0, -1), "v": Vector2(0, 1)}
warehouse_map_list = []
moves = []
i = 0
while len(input_data[i]) > 0:
    warehouse_map_list.append([input_data[i][j] for j in range(len(input_data[i]))])
    i += 1
warehouse = Warehouse(warehouse_map_list)
for k in range(i + 1, len(input_data)):
    moves += [moves_dict[c] for c in input_data[k]]

robot_pos = ()
for index, line in enumerate(warehouse_map_list):
    if line.count("@"):
        robot_pos = Vector2(line.index("@"), index)

for move in moves:
    if warehouse.try_move_robot_rec(robot_pos, move):
        robot_pos += move

print(warehouse)
print(warehouse.get_gps_sum())
