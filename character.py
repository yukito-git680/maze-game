# キャラクターの位置と移動

import maze

# キー → (x方向, y方向)
MOVES = {
    "w": (0, -1),  # 上
    "s": (0, 1),   # 下
    "a": (-1, 0),  # 左
    "d": (1, 0),   # 右
}


class Character:
    def __init__(self):
        # スタート地点から始める
        self.x, self.y = maze.find("S")
        # 歩数（実際に動けたときだけ数える）
        self.steps = 0

    def move(self, key):
        """key の方向に1マス動く。動けたら True、壁や無効なキーなら False"""
        if key not in MOVES:
            return False
        dx, dy = MOVES[key]
        nx, ny = self.x + dx, self.y + dy
        if maze.is_wall(nx, ny):
            return False
        self.x, self.y = nx, ny
        self.steps += 1
        return True

    def is_goal(self):
        """ゴールに着いたかどうか"""
        return (self.x, self.y) == maze.find("G")
