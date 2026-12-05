---
title: "3030. 找出网格的区域平均强度"
problem_id: "3030"
slug: "find-the-grid-of-region-average"
difficulty: "中等"
category: "矩阵与网格"
tags: ["数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-grid-of-region-average/"
generated: "2026-12-05"
---

# 3030. 找出网格的区域平均强度

> **难度**：中等　**主题**：数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-grid-of-region-average/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始、大小为 `m x n` 的网格 `image` ，表示一个灰度图像，其中 `image[i][j]` 表示在范围 `[0..255]` 内的某个像素强度。另给你一个<strong>非负</strong>整数 `threshold` 。

如果 `image[a][b]` 和 `image[c][d]` 满足 `|a - c| + |b - d| == 1` ，则称这两个像素是<strong>相邻像素</strong> 。

<strong>区域</strong>是一个 `3 x 3` 的子网格，且满足区域中任意两个 <strong>相邻</strong> 像素之间，像素强度的<strong>绝对差</strong><strong>小于或等于</strong>`threshold` 。

<strong>区域</strong> 内的所有像素都认为属于该区域，而一个像素 <strong>可以</strong>属于 <strong>多个</strong> 区域。

你需要计算一个下标从 <strong>0</strong> 开始、大小为 `m x n` 的网格 `result` ，其中 `result[i][j]` 是 `image[i][j]` 所属区域的 <strong>平均</strong>强度，<strong>向下取整</strong>到最接近的整数。如果 `image[i][j]` 属于多个区域，`result[i][j]` 是这些区域的<strong></strong><strong>“取整后的平均强度”</strong> 的<strong>平均值</strong>，也 <strong>向下取整</strong>到最接近的整数。如果 `image[i][j]` 不属于任何区域，则 `result[i][j]`<strong>等于</strong>`image[i][j]` 。

返回网格 `result` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/12/21/example0corrected.png)

```
输入：image = [[5,6,7,10],[8,9,10,10],[11,12,13,10]], threshold = 3
输出：[[9,9,9,9],[9,9,9,9],[9,9,9,9]]
解释：图像中存在两个区域，如图片中的阴影区域所示。第一个区域的平均强度为 9 ，而第二个区域的平均强度为 9.67 ，向下取整为 9 。两个区域的平均强度为 (9 + 9) / 2 = 9 。由于所有像素都属于区域 1 、区域 2 或两者，因此 result 中每个像素的强度都为 9 。
注意，在计算多个区域的平均值时使用了向下取整的值，因此使用区域 2 的平均强度 9 来进行计算，而不是 9.67 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2023/12/21/example1corrected.png)

```
输入：image = [[10,20,30],[15,25,35],[20,30,40],[25,35,45]], threshold = 12
输出：[[25,25,25],[27,27,27],[27,27,27],[30,30,30]]
解释：图像中存在两个区域，如图片中的阴影区域所示。第一个区域的平均强度为 25 ，而第二个区域的平均强度为 30 。两个区域的平均强度为 (25 + 30) / 2 = 27.5 ，向下取整为 27 。图像中第 0 行的所有像素属于区域 1 ，因此 result 中第 0 行的所有像素为 25 。同理，result 中第 3 行的所有像素为 30 。图像中第 1 行和第 2 行的像素属于区域 1 和区域 2 ，因此它们在 result 中的值为 27 。
```

<strong>示例 3：</strong>

```
输入：image = [[5,6,7],[8,9,10],[11,12,13]], threshold = 1
输出：[[5,6,7],[8,9,10],[11,12,13]]
解释：图像中不存在任何区域，因此对于所有像素，result[i][j] == image[i][j] 。
```

<strong>提示：</strong>

- `3 <= n, m <= 500`

- `0 <= image[i][j] <= 255`

- `0 <= threshold <= 255`

## 二、思考过程

先抓住题目的对象与目标：**找出网格的区域平均强度**。它被标记为「数组、矩阵」，难度为「中等」。

第一层思考：网格是隐式图：每个格子是顶点，上下左右是边。方向数组把邻居枚举标准化，访问标记防止重复。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **矩阵与网格**。形式化建模如下：

网格 $G$ 的顶点为 $(i,j)$，边连接四邻域：
$$(i,j)\sim(i\pm1,j),\quad(i,j)\sim(i,j\pm1).$$
对每个格子做常数次转移，总代价 $O(mn)$；方向数组把邻居枚举写成统一形式。

![矩阵与网格结构示意图](../assets/diagrams/matrix.svg)

*图：网格是隐式图，方向数组枚举四邻。*

## 四、算法设计

1. 定义方向数组
2. 遍历每个格子
3. 向合法邻居转移
4. 汇总目标格

## 五、代码实现

```python3
from typing import List


class Solution:
    def resultGrid(self, image: List[List[int]], threshold: int) -> List[List[int]]:
        m, n = len(image), len(image[0])
        acc = [[[] for _ in range(n)] for _ in range(m)]
        for i in range(m - 2):
            for j in range(n - 2):
                ok = True
                s = 0
                for di in range(3):
                    for dj in range(3):
                        s += image[i + di][j + dj]
                for di in range(3):
                    for dj in range(2):
                        if abs(image[i + di][j + dj] - image[i + di][j + dj + 1]) > threshold:
                            ok = False
                for dj in range(3):
                    for di in range(2):
                        if abs(image[i + di][j + dj] - image[i + di + 1][j + dj]) > threshold:
                            ok = False
                if ok:
                    avg = s // 9
                    for di in range(3):
                        for dj in range(3):
                            acc[i + di][j + dj].append(avg)
        res = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                res[i][j] = image[i][j] if not acc[i][j] else sum(acc[i][j]) // len(acc[i][j])
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 14 处循环；首个循环在第 7 行：`acc = [[[] for _ in range(n)] for _ in range(m)]` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 32 行 `return res` |

代码的骨架是“维护 矩阵与网格 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个格子只由邻居转移一次，访问标记保证不重复；按拓扑顺序（行优先或 BFS 层）递推不漏状态。

## 八、复杂度分析

- **时间**：O(mn)（每个格子常数次访问）
- **空间**：O(mn) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 边界越界
- 起点/终点是否为障碍
- 重复访问

## 十、算法地图

```mermaid
flowchart LR
    A["读题：找出网格的区域平均强度"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

