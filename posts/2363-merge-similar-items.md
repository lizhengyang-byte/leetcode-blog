---
title: "2363. 合并相似的物品"
problem_id: "2363"
slug: "merge-similar-items"
difficulty: "简单"
category: "哈希表"
tags: ["数组", "哈希表", "有序集合", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/merge-similar-items/"
generated: "2026-12-05"
---

# 2363. 合并相似的物品

> **难度**：简单　**主题**：数组 · 哈希表 · 有序集合 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/merge-similar-items/)

## 一、题意与约束

给你两个二维整数数组 `items1` 和 `items2` ，表示两个物品集合。每个数组 `items` 有以下特质：

- `items[i] = [value<sub>i</sub>, weight<sub>i</sub>]` 其中 `value<sub>i</sub>` 表示第 `i` 件物品的 <strong>价值</strong> ，`weight<sub>i</sub>` 表示第 `i` 件物品的 <strong>重量</strong> 。

- `items` 中每件物品的价值都是 <strong>唯一的</strong> 。

请你返回一个二维数组 `ret`，其中 `ret[i] = [value<sub>i</sub>, weight<sub>i</sub>]`， `weight<sub>i</sub>` 是所有价值为 `value<sub>i</sub>`<sub></sub>物品的 <strong>重量之和</strong> 。

<strong>注意：</strong>`ret` 应该按价值 <strong>升序</strong> 排序后返回。

<strong>示例 1：</strong>

```
输入：items1 = [[1,1],[4,5],[3,8]], items2 = [[3,1],[1,5]]
输出：[[1,6],[3,9],[4,5]]
解释：
value = 1 的物品在 items1 中 weight = 1 ，在 items2 中 weight = 5 ，总重量为 1 + 5 = 6 。
value = 3 的物品在 items1 中 weight = 8 ，在 items2 中 weight = 1 ，总重量为 8 + 1 = 9 。
value = 4 的物品在 items1 中 weight = 5 ，总重量为 5 。
所以，我们返回 [[1,6],[3,9],[4,5]] 。
```

<strong>示例 2：</strong>

```
输入：items1 = [[1,1],[3,2],[2,3]], items2 = [[2,1],[3,2],[1,3]]
输出：[[1,4],[2,4],[3,4]]
解释：
value = 1 的物品在 items1 中 weight = 1 ，在 items2 中 weight = 3 ，总重量为 1 + 3 = 4 。
value = 2 的物品在 items1 中 weight = 3 ，在 items2 中 weight = 1 ，总重量为 3 + 1 = 4 。
value = 3 的物品在 items1 中 weight = 2 ，在 items2 中 weight = 2 ，总重量为 2 + 2 = 4 。
所以，我们返回 [[1,4],[2,4],[3,4]] 。
```

<strong>示例 3：</strong>

```
输入：items1 = [[1,3],[2,2]], items2 = [[7,1],[2,2],[1,4]]
输出：[[1,7],[2,4],[7,1]]
解释：
value = 1 的物品在 items1 中 weight = 3 ，在 items2 中 weight = 4 ，总重量为 3 + 4 = 7 。
value = 2 的物品在 items1 中 weight = 2 ，在 items2 中 weight = 2 ，总重量为 2 + 2 = 4 。
value = 7 的物品在 items2 中 weight = 1 ，总重量为 1 。
所以，我们返回 [[1,7],[2,4],[7,1]] 。
```

<strong>提示：</strong>

- `1 <= items1.length, items2.length <= 1000`

- `items1[i].length == items2[i].length == 2`

- `1 <= value<sub>i</sub>, weight<sub>i</sub><= 1000`

- `items1` 中每个 `value<sub>i</sub>` 都是 <strong>唯一的</strong> 。

- `items2` 中每个 `value<sub>i</sub>` 都是 <strong>唯一的</strong> 。

## 二、思考过程

先抓住题目的对象与目标：**合并相似的物品**。它被标记为「数组、哈希表、有序集合、排序」，难度为「简单」。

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
    def mergeSimilarItems(self, items1, items2):
        from collections import defaultdict
        d=defaultdict(int)
        for v,w in items1: d[v]+=w
        for v,w in items2: d[v]+=w
        return [[k,d[k]] for k in sorted(d)]
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for v,w in items1: d[v]+=w` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 7 行 `return [[k,d[k]] for k in sorted(d)]` |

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
    A["读题：合并相似的物品"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

