# キューをインポート
from collections import deque

n = int(input())
a = [list(map(int,input().split())) for _ in range(n)]
map = [[0]*(n+2) for _ in range(n+2)]

for i in range(n+1):
    for j in range(n+1):
        if i == 0 or j == 0 : continue
        else: map[i][j] = a[i-1][j-1]

"""
# 入力を受け取る。座標の調整のため、スタート地点とゴール地点の座標を-1する。
R, C = map(int, input().split())
sy, sx = map(int, input().split())
gy, gx = map(int, input().split())

sy -= 1
sx -= 1
gy -= 1
gx -= 1

# 迷路の情報を配列Gで受け取る
G = [input() for _ in range(R)]
"""
G = map

# キューをQに入れ、スタート地点を追加
Q = deque()
Q.append([1,1])

# 未訪問と始点からの距離を管理するdistを定義。スタート地点に0を代入。
# サイズをどうすべきか検討中
dist = [[-1]*(n+1) for _ in range(n+1)]
dist[1][1] = 0

# 今回は移動する４方向を事前に用意した。
dirc = [(0, 1), (0, -1), (1, 0), (-1, 0)]

index = 0
flag = False

# キューの要素がなくなるまで処理を繰り返す。
while len(Q) > 0:
    # print(f"キューの状況は{Q}")
    y, x = Q.popleft()
    # print(f"y,xを取得しました.座標は{(y,x)}で値は{map[y][x]}です")

# 移動先で繰り返し処理
    for dy, dx in dirc:
        y2 = y + dy
        x2 = x + dx
        val = map[y2][x2]
        # print(f"座標{(y2,x2)}で値は{val}")

        if val == 0:
            # print("境界エラー")
            break
        # print(f"現在の座標は{(y2,x2)}で値は{val}")

        if index % 2 == 0:
            if map[y2][x2] > map[y][x]: continue
        else:
            if map[y][x] > map[y2][x2]: continue

    # 移動先が未訪問なら移動前の距離＋１をdistに入れて、キューに移動先の座標を追加
        if dist[y2][x2] == -1:
          dist[y2][x2] = dist[y][x] + 1
          Q.append([y2, x2])
          index += 1
        
        if y2 == n and x2 == n: flag = True
"""
# mapの(n,n)の位置を出力
print(map[n-1][n-1])
# distがどんな構造になってるか確認
print(dist)
# ゴールの距離を出力
print(dist[n-1][n-1])
"""
# index
if flag == True:
    print(index+1)
else: print(-1)
