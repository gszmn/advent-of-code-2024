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
    def __eq__(self, value):
        return self.x == value.x and self.y == value.y
    def __mul__(self, other):
        return Vector2(self.x * other, self.y * other)
    def get_coords(self):
        return (self.x, self.y)
    def left():
        return Vector2(-1, 0)
    def right():
        return Vector2(1, 0)
    def up():
        return Vector2(0, -1)
    def down():
        return Vector2(0, 1)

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
        self.modify_val(start + Vector2.right(), ".")
        self.modify_val(end, "[")
        self.modify_val(end + Vector2.right(), "]")
    def try_move_box_rec(self, start: Vector2, dir: Vector2, actually_move: bool = True):
        if dir == Vector2.left() or dir == Vector2.right():
            empty_check_dir = dir if dir == Vector2.left() else dir * 2
            if self[start + empty_check_dir] == ".":
                if actually_move:
                    self.move_box(start, start + dir)
                return True

            box_check_dir = dir * 2
            if self[start + box_check_dir] == "[" and self.try_move_box_rec(start + box_check_dir, dir):
                if actually_move:
                    self.move_box(start, start + dir)
                return True

        if dir == Vector2.up() or dir == Vector2.down():
            start_right = start + Vector2.right()
            if self[start + dir] == "#" or self[start_right + dir] == "#":
                return False

            if self[start + dir] == "." and self[start_right + dir] == ".":
                if actually_move:
                    self.move_box(start, start + dir)
                return True

            can_move = True
            if self[start + dir] == "[":
                can_move = can_move and self.try_move_box_rec(start + dir, dir, False)
            elif self[start + dir] == "]":
                can_move = can_move and self.try_move_box_rec(start + dir + Vector2.left(), dir, False)
            if self[start_right + dir] == "[":
                can_move = can_move and self.try_move_box_rec(start_right + dir, dir, False)
            elif self[start_right + dir] == "]":
                # already handled in the first case
                pass

            if can_move:
                if self[start + dir] == "[":
                    self.try_move_box_rec(start + dir, dir, True)
                elif self[start + dir] == "]":
                    self.try_move_box_rec(start + dir + Vector2.left(), dir, True)
                if self[start_right + dir] == "[":
                    self.try_move_box_rec(start_right + dir, dir, True)

                if actually_move:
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
        if self[start + dir] == "[" and self.try_move_box_rec(start + dir, dir):
            self.move_robot(start, start + dir)
            return True
        if self[start + dir] == "]" and self.try_move_box_rec(start + dir + Vector2.left(), dir):
            self.move_robot(start, start + dir)
            return True
        return False
    
    def get_gps_sum(self):
        gps_sum = 0
        for row_ind, row in enumerate(self.wmap):
            for col_ind, val in enumerate(row):
                if val == "[":
                    gps_sum += 100 * row_ind + col_ind
        return gps_sum


with open("15.txt", "r") as input_file:
    input_data = [l.strip() for l in input_file.readlines()]

moves_dict = {"<": Vector2(-1, 0), ">": Vector2(1, 0), "^": Vector2(0, -1), "v": Vector2(0, 1)}
warehouse_map_list = []
moves = []
i = 0
while len(input_data[i]) > 0:
    row = []
    for c in input_data[i]:
        if c == "O":
            row += ["[", "]"]
        elif c == "@":
            row += ["@", "."]
        else:
            row += [c, c]
    warehouse_map_list.append(row)
    i += 1
warehouse = Warehouse(warehouse_map_list)
for k in range(i + 1, len(input_data)):
    moves += [moves_dict[c] for c in input_data[k]]

robot_pos = ()
for index, line in enumerate(warehouse_map_list):
    if line.count("@"):
        robot_pos = Vector2(line.index("@"), index)

print(warehouse)

for move in moves:
    if warehouse.try_move_robot_rec(robot_pos, move):
        robot_pos += move
    print(warehouse)
    print(move)
    input()

print(warehouse)
print(warehouse.get_gps_sum())
