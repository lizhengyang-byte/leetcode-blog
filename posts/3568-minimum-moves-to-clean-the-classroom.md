---
title: "3568. 清理教室的最少移动"
problem_id: "3568"
slug: "minimum-moves-to-clean-the-classroom"
difficulty: "中等"
category: "哈希表"
tags: ["位运算", "广度优先搜索", "数组", "哈希表", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-moves-to-clean-the-classroom/"
generated: "2026-12-05"
---

# 3568. 清理教室的最少移动

> **难度**：中等　**主题**：位运算 · 广度优先搜索 · 数组 · 哈希表 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-moves-to-clean-the-classroom/)

## 一、题意与约束

给你一个 `m x n` 的网格图 `classroom`，其中一个学生志愿者负责清理散布在教室里的垃圾。网格图中的每个单元格是以下字符之一：

- `'S'` ：学生的起始位置

- `'L'` ：必须收集的垃圾（收集后，该单元格变为空白）

- `'R'` ：重置区域，可以将学生的能量恢复到最大值，无论学生当前的能量是多少（可以多次使用）

- `'X'` ：学生无法通过的障碍物

- `'.'` ：空白空间

同时给你一个整数 `energy`，表示学生的最大能量容量。学生从起始位置 `'S'` 开始，带着 `energy` 的能量出发。

每次移动到相邻的单元格（上、下、左或右）会消耗 1 单位能量。如果能量为 0，学生此时只有处在 `'R'` 格子时可以继续移动，此区域会将能量恢复到 <strong>最大</strong> 能量值 `energy`。

返回收集所有垃圾所需的 <strong>最少</strong> 移动次数，如果无法完成，返回 `-1`。

<strong>示例 1：</strong>

<strong>输入:</strong> classroom = ["S.", "XL"], energy = 2

<strong>输出:</strong> 2

<strong>解释:</strong>

- 学生从单元格 `(0, 0)` 开始，带着 2 单位的能量。

- 由于单元格 `(1, 0)` 有一个障碍物 'X'，学生无法直接向下移动。

- 收集所有垃圾的有效移动序列如下：

- 移动 1：从 `(0, 0)` → `(0, 1)`，消耗 1 单位能量，剩余 1 单位。

- 移动 2：从 `(0, 1)` → `(1, 1)`，收集垃圾 `'L'`。

- 学生通过 2 次移动收集了所有垃圾。因此，输出为 2。

<strong>示例 2：</strong>

<strong>输入:</strong> classroom = ["LS", "RL"], energy = 4

<strong>输出:</strong> 3

<strong>解释:</strong>

- 学生从单元格 `(0, 1)` 开始，带着 4 单位的能量。

- 收集所有垃圾的有效移动序列如下：

- 移动 1：从 `(0, 1)` → `(0, 0)`，收集第一个垃圾 `'L'`，消耗 1 单位能量，剩余 3 单位。

- 移动 2：从 `(0, 0)` → `(1, 0)`，到达 `'R'` 重置区域，恢复能量为 4。

- 移动 3：从 `(1, 0)` → `(1, 1)`，收集第二个垃圾 `'L'`。

- 学生通过 3 次移动收集了所有垃圾。因此，输出是 3。

<strong>示例 3：</strong>

<strong>输入:</strong> classroom = ["L.S", "RXL"], energy = 3

<strong>输出:</strong> -1

<strong>解释:</strong>

没有有效路径可以收集所有 `'L'`。

<strong>提示：</strong>

- `1 <= m == classroom.length <= 20`

- `1 <= n == classroom[i].length <= 20`

- `classroom[i][j]` 是 `'S'`、`'L'`、`'R'`、`'X'` 或 `'.'` 之一

- `1 <= energy <= 50`

- 网格图中恰好有 <strong>一个</strong> `'S'`。

- 网格图中 <strong>最多</strong> 有 10 个 `'L'` 单元格。

## 二、思考过程

先抓住题目的对象与目标：**清理教室的最少移动**。它被标记为「位运算、广度优先搜索、数组、哈希表」，难度为「中等」。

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
from typing import List
from collections import deque

class Solution:
    def minMoves(self, classroom: List[str], energy: int) -> int:
        m = len(classroom)
        n = len(classroom[0])
        L = []
        sr = sc = -1
        for i in range(m):
            for j in range(n):
                ch = classroom[i][j]
                if ch == 'S':
                    sr, sc = i, j
                elif ch == 'L':
                    L.append((i, j))
        lidx = {pos: b for b, pos in enumerate(L)}
        full = (1 << len(L)) - 1
        best = {}
        start_mask = 1 << lidx[(sr, sc)] if (sr, sc) in lidx else 0
        q = deque()
        q.append((sr, sc, start_mask, energy, 0))
        best[(sr, sc, start_mask)] = energy
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while q:
            r, c, mask, e, mv = q.popleft()
            if mask == full:
                return mv
            if classroom[r][c] == 'R':
                e = energy
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if not (0 <= nr < m and 0 <= nc < n):
                    continue
                if classroom[nr][nc] == 'X':
                    continue
                if e <= 0:
                    continue
                ne = e - 1
                nm = mask
                if (nr, nc) in lidx:
                    nm |= 1 << lidx[(nr, nc)]
                if classroom[nr][nc] == 'R':
                    ne = energy
                key = (nr, nc, nm)
                if best.get(key, -1) >= ne:
                    continue
                best[key] = ne
                q.append((nr, nc, nm, ne, mv + 1))
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 10 行：`for i in range(m):` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 28 行 `return mv`；第 50 行 `return -1` |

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
    A["读题：清理教室的最少移动"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

