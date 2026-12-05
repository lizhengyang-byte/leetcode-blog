---
title: "3923. 得到目标点的最少代数"
problem_id: "3923"
slug: "minimum-generations-to-target-point"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-generations-to-target-point/"
generated: "2026-12-05"
---

# 3923. 得到目标点的最少代数

> **难度**：中等　**主题**：数组 · 哈希表 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-generations-to-target-point/)

## 一、题意与约束

给你一个二维整数数组 `points` ，其中 `points[i] = [x<sub>i</sub>, y<sub>i</sub>, z<sub>i</sub>]` 表示三维空间中的一个点，以及一个表示目标点的整数数组 `target` 。

定义 <strong>第 0 代</strong>为初始点列表。对于每个整数 `k >= 1`，按如下方式形成第 `k` 代：

- 考虑从第 0 代到第 `k - 1` 代产生的所有点中提取的每一对两个 <strong>不同的</strong>点 `a = [x<sub>1</sub>, y<sub>1</sub>, z<sub>1</sub>]` 和 `b = [x<sub>2</sub>, y<sub>2</sub>, z<sub>2</sub>]`。

- 对于每一对这样的点，计算 `c = [floor((x<sub>1</sub>+ x<sub>2</sub>) / 2), floor((y<sub>1</sub>+ y<sub>2</sub>) / 2), floor((z<sub>1</sub>+ z<sub>2</sub>) / 2)]` 并将每一个这样的 `c` 收集到第 `k` 代中。

- 第 `k` 代中的所有点都是由第 0 代到第 `k - 1` 代中的点 <strong>同时</strong>产生的。

- 在第 `k` 代形成之后，第 `k` 代中的点将被视为可用于形成后代。

返回使 `target` 出现在第 0 代到第 `k` 代之中的 <strong>最小</strong>整数 `k`。如果 `target` 已经在初始点中，则返回 0。如果无法获得 `target`，则返回 -1。

注意：

- <strong>floor</strong> 表示向 <strong>下</strong>取整到最接近的整数。

- “两个 <strong>不同的</strong>点”意味着选择的两个点必须具有 <strong>不同的</strong> `(x, y, z)` 坐标。一个点不能与自身配对，并且具有 <strong>完全相同</strong>坐标的两个点也不可以配对。

<strong>示例 1：</strong>

<strong>输入：</strong> points = [[0,0,0],[6,6,6]], target = [3,3,3]

<strong>输出：</strong> 1

<strong>解释：</strong>

- <strong>第 0 代：</strong> 初始 `points = [[0, 0, 0], [6, 6, 6]]`。

- `target = [3, 3, 3]` 不存在于第 0 代中。

- <strong>第 1 代：</strong> 对于第 0 代中的每一对点，我们创建新的点。

- 使用 `[0, 0, 0]` 和 `[6, 6, 6]`，我们生成 `[3, 3, 3]`。

- 第 1 代之后，`points = [[0, 0, 0], [6, 6, 6], [3, 3, 3]]`。

- `target = [3, 3, 3]` 在第 1 代中被找到，因此最小的 `k` 为 1。

<strong>示例 2：</strong>

<strong>输入：</strong> points = [[0,0,0],[5,5,5]], target = [1,1,1]

<strong>输出：</strong> 2

<strong>解释：</strong>

- <strong>第 0 代：</strong> 初始 `points = [[0, 0, 0], [5, 5, 5]]`。

- `target = [1, 1, 1]` 不存在于第 0 代中。

- <strong>第 1 代：</strong> 对于第 0 代中的每一对点，我们创建新的点。

- 使用 `[0, 0, 0]` 和 `[5, 5, 5]`，我们生成 `[2, 2, 2]`。

- 第 1 代之后，`points = [[0, 0, 0], [5, 5, 5], [2, 2, 2]]`。

- <strong>第 2 代：</strong> 对于第 1 代之后可用的每一对点，我们创建新的点。

- 使用 `[0, 0, 0]` 和 `[5, 5, 5]`，我们生成 `[2, 2, 2]`。

- 使用 `[0, 0, 0]` 和 `[2, 2, 2]`，我们生成 `[1, 1, 1]`。

- 使用 `[5, 5, 5]` 和 `[2, 2, 2]`，我们生成 `[3, 3, 3]`。

- 第 2 代之后，`points = [[0, 0, 0], [5, 5, 5], [2, 2, 2], [1, 1, 1], [3, 3, 3]]`。

- `target = [1, 1, 1]` 在第 2 代中被找到，因此最小的 `k` 为 2。

<strong>示例 3：</strong>

<strong>输入：</strong> points = [[0,0,0],[2,2,2],[3,3,3]], target = [2,2,2]

<strong>输出：</strong> 0

<strong>解释：</strong>

- <strong>第 0 代：</strong> 初始 `points = [[0, 0, 0], [2, 2, 2], [3, 3, 3]]`。

- `target = [2, 2, 2]` 已经存在于第 0 代中，因此最小的 `k` 为 0。

<strong>示例 4：</strong>

<strong>输入：</strong> points = [[1,2,3]], target = [5,5,5]

<strong>输出：</strong> -1

<strong>解释：</strong>

- 只有一个初始点可用，因此无法生成新点。

- 因此，无法获得目标，答案为 -1。

<strong>提示：</strong>

- `1 <= points.length <= 20`

- `points[i] = [x<sub>i</sub>, y<sub>i</sub>, z<sub>i</sub>]`

- `0 <= x<sub>i</sub>, y<sub>i</sub>, z<sub>i</sub><= 6`

- `target.length == 3`

- `​​​​​​​0 <= target[i] <= 6`

- 初始点集合不包含重复项。

## 二、思考过程

先抓住题目的对象与目标：**得到目标点的最少代数**。它被标记为「数组、哈希表、模拟」，难度为「中等」。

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

class Solution:
    def minGenerations(self, points: List[List[int]], target: List[int]) -> int:
        known = {tuple(p) for p in points}
        t = tuple(target)
        if t in known:
            return 0
        step = 0
        while True:
            pts = list(known)
            new = set()
            for i in range(len(pts)):
                a = pts[i]
                for j in range(i + 1, len(pts)):
                    b = pts[j]
                    new.add(tuple((a[q] + b[q]) // 2 for q in range(3)))
            new -= known
            if not new:
                return -1
            step += 1
            if t in new:
                return step
            known |= new

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`known = {tuple(p) for p in points}` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 8 行 `return 0`；第 20 行 `return -1` |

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
    A["读题：得到目标点的最少代数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

