---
title: "1743. 从相邻元素对还原数组"
problem_id: "1743"
slug: "restore-the-array-from-adjacent-pairs"
difficulty: "中等"
category: "哈希表"
tags: ["深度优先搜索", "数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/restore-the-array-from-adjacent-pairs/"
generated: "2026-12-05"
---

# 1743. 从相邻元素对还原数组

> **难度**：中等　**主题**：深度优先搜索 · 数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/restore-the-array-from-adjacent-pairs/)

## 一、题意与约束

存在一个由 `n` 个不同元素组成的整数数组 `nums` ，但你已经记不清具体内容。好在你还记得 `nums` 中的每一对相邻元素。

给你一个二维整数数组 `adjacentPairs` ，大小为 `n - 1` ，其中每个 `adjacentPairs[i] = [u<sub>i</sub>, v<sub>i</sub>]` 表示元素 `u<sub>i</sub>` 和 `v<sub>i</sub>` 在 `nums` 中相邻。

题目数据保证所有由元素 `nums[i]` 和 `nums[i+1]` 组成的相邻元素对都存在于 `adjacentPairs` 中，存在形式可能是 `[nums[i], nums[i+1]]` ，也可能是 `[nums[i+1], nums[i]]` 。这些相邻元素对可以 <strong>按任意顺序</strong> 出现。

返回 <strong>原始数组</strong><em></em>`nums`<em></em>。如果存在多种解答，返回 <strong>其中任意一个</strong> 即可。

<strong>示例 1：</strong>

```
输入：adjacentPairs = [[2,1],[3,4],[3,2]]
输出：[1,2,3,4]
解释：数组的所有相邻元素对都在 adjacentPairs 中。
特别要注意的是，adjacentPairs[i] 只表示两个元素相邻，并不保证其 左-右 顺序。
```

<strong>示例 2：</strong>

```
输入：adjacentPairs = [[4,-2],[1,4],[-3,1]]
输出：[-2,4,1,-3]
解释：数组中可能存在负数。
另一种解答是 [-3,1,4,-2] ，也会被视作正确答案。
```

<strong>示例 3：</strong>

```
输入：adjacentPairs = [[100000,-100000]]
输出：[100000,-100000]
```

<strong>提示：</strong>

- `nums.length == n`

- `adjacentPairs.length == n - 1`

- `adjacentPairs[i].length == 2`

- `2 <= n <= 10⁵`

- `-10⁵<= nums[i], u<sub>i</sub>, v<sub>i</sub><= 10⁵`

- 题目数据保证存在一些以 `adjacentPairs` 作为元素对的数组 `nums`

## 二、思考过程

先抓住题目的对象与目标：**从相邻元素对还原数组**。它被标记为「深度优先搜索、数组、哈希表」，难度为「中等」。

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
    def restoreArray(self, adjacentPairs):
        from collections import defaultdict
        g = defaultdict(list)
        for a, b in adjacentPairs:
            g[a].append(b)
            g[b].append(a)
        start = None
        for v, nb in g.items():
            if len(nb) == 1:
                start = v
                break
        res = [start]
        prev = None
        cur = start
        while True:
            nxt = None
            for nb in g[cur]:
                if nb != prev:
                    nxt = nb
                    break
            if nxt is None:
                break
            res.append(nxt)
            prev, cur = cur, nxt
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for a, b in adjacentPairs:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 26 行 `return res` |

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
    A["读题：从相邻元素对还原数组"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

