---
title: "3588. 找到最大三角形面积"
problem_id: "3588"
slug: "find-maximum-area-of-a-triangle"
difficulty: "中等"
category: "哈希表"
tags: ["贪心", "几何", "数组", "哈希表", "数学", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-maximum-area-of-a-triangle/"
generated: "2026-12-05"
---

# 3588. 找到最大三角形面积

> **难度**：中等　**主题**：贪心 · 几何 · 数组 · 哈希表 · 数学 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-maximum-area-of-a-triangle/)

## 一、题意与约束

给你一个二维数组 `coords`，大小为 `n x 2`，表示一个无限笛卡尔平面上 `n` 个点的坐标。

找出一个 <strong>最大</strong> 三角形的 <strong>两倍</strong>面积，其中三角形的三个顶点来自 `coords` 中的任意三个点，并且该三角形至少有一条边与 x 轴或 y 轴平行。严格地说，如果该三角形的最大面积为 `A`，则返回 `2 * A`。

如果不存在这样的三角形，返回 -1。

<strong>注意</strong>，三角形的面积 <strong>不能</strong> 为零。

<strong>示例 1：</strong>

<strong>输入：</strong> coords = [[1,1],[1,2],[3,2],[3,3]]

<strong>输出：</strong> 2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2025/04/19/image-20250420010047-1.png)

图中的三角形的底边为 1，高为 2。因此，它的面积为 `1/2 * 底边 * 高 = 1`。

<strong>示例 2：</strong>

<strong>输入：</strong> coords = [[1,1],[2,2],[3,3]]

<strong>输出：</strong> -1

<strong>解释：</strong>

唯一可能的三角形的顶点是 `(1, 1)`、`(2, 2)` 和 `(3, 3)`。它的任意边都不与 x 轴或 y 轴平行。

<strong>提示：</strong>

- `1 <= n == coords.length <= 10⁵`

- `1 <= coords[i][0], coords[i][1] <= 10⁶`

- 所有 `coords[i]` 都是 <strong>唯一</strong> 的。

## 二、思考过程

先抓住题目的对象与目标：**找到最大三角形面积**。它被标记为「贪心、几何、数组、哈希表」，难度为「中等」。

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
    def maxArea(self, coords: List[List[int]]) -> int:
        rows = {}
        cols = {}
        for x, y in coords:
            rows.setdefault(y, []).append(x)
            cols.setdefault(x, []).append(y)
        minY = min(y for x, y in coords)
        maxY = max(y for x, y in coords)
        minX = min(x for x, y in coords)
        maxX = max(x for x, y in coords)
        best = 0
        for y, xs in rows.items():
            if len(xs) < 2:
                continue
            base = max(xs) - min(xs)
            h = max(abs(maxY - y), abs(minY - y))
            best = max(best, base * h)
        for x, ys in cols.items():
            if len(ys) < 2:
                continue
            base = max(ys) - min(ys)
            w = max(abs(maxX - x), abs(minX - x))
            best = max(best, base * w)
        return best if best > 0 else -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 5 行：`for x, y in coords:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 25 行 `return best if best > 0 else -1` |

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
    A["读题：找到最大三角形面积"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

