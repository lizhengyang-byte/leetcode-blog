---
title: "815. 公交路线"
problem_id: "815"
slug: "bus-routes"
difficulty: "困难"
category: "哈希表"
tags: ["广度优先搜索", "数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/bus-routes/"
generated: "2026-12-05"
---

# 815. 公交路线

> **难度**：困难　**主题**：广度优先搜索 · 数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/bus-routes/)

## 一、题意与约束

给你一个数组 `routes` ，表示一系列公交线路，其中每个 `routes[i]` 表示一条公交线路，第 `i` 辆公交车将会在上面循环行驶。

- 例如，路线 `routes[0] = [1, 5, 7]` 表示第 `0` 辆公交车会一直按序列 `1 -> 5 -> 7 -> 1 -> 5 -> 7 -> 1 -> ...` 这样的车站路线行驶。

现在从 `source` 车站出发（初始时不在公交车上），要前往 `target` 车站。 期间仅可乘坐公交车。

求出 <strong>最少乘坐的公交车数量</strong> 。如果不可能到达终点车站，返回 `-1` 。

<strong>示例 1：</strong>

```
输入：routes = [[1,2,7],[3,6,7]], source = 1, target = 6
输出：2
解释：最优策略是先乘坐第一辆公交车到达车站 7 , 然后换乘第二辆公交车到车站 6 。 
```

<strong>示例 2：</strong>

```
输入：routes = [[7,12],[4,5,15],[6],[15,19],[9,12,13]], source = 15, target = 12
输出：-1
```

<strong>提示：</strong>

- `1 <= routes.length <= 500`.

- `1 <= routes[i].length <= 10⁵`

- `routes[i]` 中的所有值 <strong>互不相同</strong>

- `sum(routes[i].length) <= 10⁵`

- `0 <= routes[i][j] < 10⁶`

- `0 <= source, target < 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**公交路线**。它被标记为「广度优先搜索、数组、哈希表」，难度为「困难」。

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
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:
        from collections import deque
        if source == target:
            return 0
        stop2routes = {}
        for i, r in enumerate(routes):
            for s in r:
                stop2routes.setdefault(s, []).append(i)
        q = deque([(source, 0)])
        seen_stop = {source}
        seen_route = set()
        while q:
            s, d = q.popleft()
            for r in stop2routes.get(s, []):
                if r in seen_route:
                    continue
                seen_route.add(r)
                for t in routes[r]:
                    if t == target:
                        return d + 1
                    if t not in seen_stop:
                        seen_stop.add(t)
                        q.append((t, d+1))
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 7 行：`for i, r in enumerate(routes):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 5 行 `return 0`；第 21 行 `return d + 1` |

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
    A["读题：公交路线"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

