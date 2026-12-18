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


def show(player=None):
    """迷路を画面に表示する。player=(x, y) を渡すとその位置に "@" を表示"""
    for y, row in enumerate(MAZE):
        if player is not None and player[1] == y:
            x = player[0]
            row = row[:x] + "@" + row[x + 1:]
        print(row)


if __name__ == "__main__":
    show()
    print("スタート:", find("S"))
    print("ゴール:", find("G"))
