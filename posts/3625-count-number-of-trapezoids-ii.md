---
title: "3625. 统计梯形的数目 II"
problem_id: "3625"
slug: "count-number-of-trapezoids-ii"
difficulty: "困难"
category: "哈希表"
tags: ["几何", "数组", "哈希表", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-number-of-trapezoids-ii/"
generated: "2026-12-05"
---

# 3625. 统计梯形的数目 II

> **难度**：困难　**主题**：几何 · 数组 · 哈希表 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-number-of-trapezoids-ii/)

## 一、题意与约束

给你一个二维整数数组 `points`，其中 `points[i] = [x<sub>i</sub>, y<sub>i</sub>]` 表示第 `i` 个点在笛卡尔平面上的坐标。

返回可以从 `points` 中任意选择四个不同点组成的梯形的数量。

<strong>梯形</strong> 是一种凸四边形，具有 <strong>至少一对</strong>平行边。两条直线平行当且仅当它们的斜率相同。

<strong>示例 1：</strong>

<strong>输入：</strong> points = [[-3,2],[3,0],[2,3],[3,2],[2,-3]]

<strong>输出：</strong> 2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/04/29/desmos-graph-4.png)

![题面示意图](https://assets.leetcode.com/uploads/2025/04/29/desmos-graph-3.png)

有两种不同方式选择四个点组成一个梯形：

- 点 `[-3,2], [2,3], [3,2], [2,-3]` 组成一个梯形。

- 点 `[2,3], [3,2], [3,0], [2,-3]` 组成另一个梯形。

<strong>示例 2：</strong>

<strong>输入：</strong> points = [[0,0],[1,0],[0,1],[2,1]]

<strong>输出：</strong> 1

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/04/29/desmos-graph-5.png)

只有一种方式可以组成一个梯形。

<strong>提示：</strong>

- `4 <= points.length <= 500`

- `–1000 <= x<sub>i</sub>, y<sub>i</sub><= 1000`

- 所有点两两不同。

## 二、思考过程

先抓住题目的对象与目标：**统计梯形的数目 II**。它被标记为「几何、数组、哈希表、数学」，难度为「困难」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
class Solution:
    def countTrapezoids(self, points: list[list[int]]) -> int:
        from math import gcd
        from collections import defaultdict
        n = len(points)
        groups = defaultdict(list)
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                dx, dy = x2 - x1, y2 - y1
                if dx < 0 or (dx == 0 and dy < 0):
                    dx, dy = -dx, -dy
                g = gcd(abs(dx), abs(dy))
                dx //= g
                dy //= g
                groups[(dx, dy)].append((i, j))
        total = 0
        for (dx, dy), segs in groups.items():
            k = len(segs)
            deg = defaultdict(int)
            lines = defaultdict(set)
            for i, j in segs:
                deg[i] += 1
                deg[j] += 1
                x1, y1 = points[i]
                x2, y2 = points[j]
                c = dx * y1 - dy * x1
                lines[c].add(i)
                lines[c].add(j)
            cnt = k * (k - 1) // 2
            for d in deg.values():
                cnt -= d * (d - 1) // 2
            for pts in lines.values():
                m = len(pts)
                if m >= 4:
                    cnt -= 3 * (m * (m - 1) * (m - 2) * (m - 3) // 24)
            total += cnt
        # subtract parallelograms (two pairs of parallel opposite sides)
        mids = defaultdict(lambda: defaultdict(int))
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                dx, dy = x2 - x1, y2 - y1
                if dx < 0 or (dx == 0 and dy < 0):
                    dx, dy = -dx, -dy
                g = gcd(abs(dx), abs(dy))
                dx //= g
                dy //= g
                mids[(x1 + x2, y1 + y2)][(dx, dy)] += 1
        para = 0
        for dirs in mids.values():
            c = sum(dirs.values())
            para += c * (c - 1) // 2
            for v in dirs.values():
                para -= v * (v - 1) // 2
        return total - para

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 10 处循环；首个循环在第 7 行：`for i in range(n):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 58 行 `return total - para` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：统计梯形的数目 II"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

