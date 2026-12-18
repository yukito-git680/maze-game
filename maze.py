# 迷路のデータと表示
# "#" = 壁, " " = 通路, "S" = スタート, "G" = ゴール

MAZE = [
    "##########",
    "#S   #   #",
    "# ## # # #",
    "#  #   # #",
    "## ##### #",
    "#      # #",
    "# #### # #",
    "#    #  G#",
    "##########",
]


def find(mark):
    """迷路の中から mark（"S" や "G"）の位置を (x, y) で返す"""
    for y, row in enumerate(MAZE):
        x = row.find(mark)
        if x != -1:
            return x, y
    return None


def is_wall(x, y):
    """(x, y) が壁かどうか"""
    return MAZE[y][x] == "#"


def show():
    """迷路を画面に表示する"""
    for row in MAZE:
        print(row)


if __name__ == "__main__":
    show()
    print("スタート:", find("S"))
    print("ゴール:", find("G"))
