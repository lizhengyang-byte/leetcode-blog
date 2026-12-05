---
title: "1001. 网格照明"
problem_id: "1001"
slug: "grid-illumination"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/grid-illumination/"
generated: "2026-12-05"
---

# 1001. 网格照明

> **难度**：困难　**主题**：数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/grid-illumination/)

## 一、题意与约束

在大小为 `n x n` 的网格 `grid` 上，每个单元格都有一盏灯，最初灯都处于 <strong>关闭</strong> 状态。

给你一个由灯的位置组成的二维数组 `lamps` ，其中 `lamps[i] = [row<sub>i</sub>, col<sub>i</sub>]` 表示 <strong>打开</strong> 位于 `grid[row<sub>i</sub>][col<sub>i</sub>]` 的灯。即便同一盏灯可能在 `lamps` 中多次列出，不会影响这盏灯处于 <strong>打开</strong> 状态。

当一盏灯处于打开状态，它将会照亮 <strong>自身所在单元格</strong> 以及同一 <strong>行</strong> 、同一 <strong>列</strong> 和两条 <strong>对角线</strong> 上的 <strong>所有其他单元格</strong> 。

另给你一个二维数组 `queries` ，其中 `queries[j] = [row<sub>j</sub>, col<sub>j</sub>]` 。对于第 `j` 个查询，如果单元格 `[row<sub>j</sub>, col<sub>j</sub>]` 是被照亮的，则查询结果为 `1` ，否则为 `0` 。在第 `j` 次查询之后 [按照查询的顺序] ，<strong>关闭</strong> 位于单元格 `grid[row<sub>j</sub>][col<sub>j</sub>]` 上及相邻 8 个方向上（与单元格 `grid[row<sub>i</sub>][col<sub>i</sub>]` 共享角或边）的任何灯。

返回一个整数数组 `ans` 作为答案， `ans[j]` 应等于第 `j` 次查询 `queries[j]` 的结果，`1` 表示照亮，`0` 表示未照亮。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/08/19/illu_1.jpg)

```
输入：n = 5, lamps = [[0,0],[4,4]], queries = [[1,1],[1,0]]
输出：[1,0]
解释：最初所有灯都是关闭的。在执行查询之前，打开位于 [0, 0] 和 [4, 4] 的灯。第 0 次查询检查 grid[1][1] 是否被照亮（蓝色方框）。该单元格被照亮，所以 ans[0] = 1 。然后，关闭红色方框中的所有灯。

第 1 次查询检查 grid[1][0] 是否被照亮（蓝色方框）。该单元格没有被照亮，所以 ans[1] = 0 。然后，关闭红色矩形中的所有灯。
```

<strong>示例 2：</strong>

```
输入：n = 5, lamps = [[0,0],[4,4]], queries = [[1,1],[1,1]]
输出：[1,1]
```

<strong>示例 3：</strong>

```
输入：n = 5, lamps = [[0,0],[0,4]], queries = [[0,4],[0,1],[1,4]]
输出：[1,1,0]
```

<strong>提示：</strong>

- `1 <= n <= 10⁹`

- `0 <= lamps.length <= 20000`

- `0 <= queries.length <= 20000`

- `lamps[i].length == 2`

- `0 <= row<sub>i</sub>, col<sub>i</sub>< n`

- `queries[j].length == 2`

- `0 <= row<sub>j</sub>, col<sub>j</sub>< n`

## 二、思考过程

先抓住题目的对象与目标：**网格照明**。它被标记为「数组、哈希表」，难度为「困难」。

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
    def gridIllumination(self, n, lamps, queries):
        from collections import defaultdict
        rows = defaultdict(int)
        cols = defaultdict(int)
        d1 = defaultdict(int)
        d2 = defaultdict(int)
        lamp_set = set()
        for r, c in lamps:
            if (r, c) in lamp_set:
                continue
            lamp_set.add((r, c))
            rows[r] += 1
            cols[c] += 1
            d1[r - c] += 1
            d2[r + c] += 1
        res = []
        for r, c in queries:
            if rows[r] or cols[c] or d1[r - c] or d2[r + c]:
                res.append(1)
            else:
                res.append(0)
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    rr, cc = r + dr, c + dc
                    if (rr, cc) in lamp_set:
                        lamp_set.discard((rr, cc))
                        rows[rr] -= 1
                        cols[cc] -= 1
                        d1[rr - cc] -= 1
                        d2[rr + cc] -= 1
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 9 行：`for r, c in lamps:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 32 行 `return res` |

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
    A["读题：网格照明"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

