---
title: "1036. 逃离大迷宫"
problem_id: "1036"
slug: "escape-a-large-maze"
difficulty: "困难"
category: "哈希表"
tags: ["深度优先搜索", "广度优先搜索", "数组", "哈希表", "双向搜索"]
language: "Python 3"
source: "https://leetcode.cn/problems/escape-a-large-maze/"
generated: "2026-12-05"
---

# 1036. 逃离大迷宫

> **难度**：困难　**主题**：深度优先搜索 · 广度优先搜索 · 数组 · 哈希表 · 双向搜索　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/escape-a-large-maze/)

## 一、题意与约束

在一个 10⁶ x 10⁶ 的网格中，每个网格上方格的坐标为 `(x, y)` 。

现在从源方格 `source = [s<sub>x</sub>, s<sub>y</sub>]` 开始出发，意图赶往目标方格 `target = [t<sub>x</sub>, t<sub>y</sub>]` 。数组 `blocked` 是封锁的方格列表，其中每个 `blocked[i] = [x<sub>i</sub>, y<sub>i</sub>]` 表示坐标为 `(x<sub>i</sub>, y<sub>i</sub>)` 的方格是禁止通行的。

每次移动，都可以走到网格中在四个方向上相邻的方格，只要该方格 <strong>不</strong> 在给出的封锁列表 `blocked` 上。同时，不允许走出网格。

只有在可以通过一系列的移动从源方格 `source` 到达目标方格 `target` 时才返回 `true`。否则，返回 `false`。

<strong>示例 1：</strong>

```
输入：blocked = [[0,1],[1,0]], source = [0,0], target = [0,2]
输出：false
解释：
从源方格无法到达目标方格，因为我们无法在网格中移动。
无法向北或者向东移动是因为方格禁止通行。
无法向南或者向西移动是因为不能走出网格。
```

<strong>示例 2：</strong>

```
输入：blocked = [], source = [0,0], target = [999999,999999]
输出：true
解释：
因为没有方格被封锁，所以一定可以到达目标方格。
```

<strong>提示：</strong>

- `0 <= blocked.length <= 200`

- `blocked[i].length == 2`

- `0 <= x<sub>i</sub>, y<sub>i</sub>< 10⁶`

- `source.length == target.length == 2`

- `0 <= s<sub>x</sub>, s<sub>y</sub>, t<sub>x</sub>, t<sub>y</sub>< 10⁶`

- `source != target`

- 题目数据保证 `source` 和 `target` 不在封锁列表内

## 二、思考过程

先抓住题目的对象与目标：**逃离大迷宫**。它被标记为「深度优先搜索、广度优先搜索、数组、哈希表」，难度为「困难」。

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
    def isEscapePossible(self, blocked, source, target):
        blocked = set(map(tuple, blocked))
        LIMIT = 200 * 200
        def bfs(start, end):
            from collections import deque
            q = deque([start])
            seen = {start}
            while q:
                if len(seen) > LIMIT:
                    return True
                x, y = q.popleft()
                if (x, y) == tuple(end):
                    return True
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < 1000000 and 0 <= ny < 1000000 and (nx, ny) not in blocked and (nx, ny) not in seen:
                        seen.add((nx, ny))
                        q.append((nx, ny))
            return False
        return bfs(tuple(source), tuple(target)) and bfs(tuple(target), tuple(source))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 9 行：`while q:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序；搜索函数展开状态空间 |
| 返回 | 第 11 行 `return True`；第 14 行 `return True` |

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
    A["读题：逃离大迷宫"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

