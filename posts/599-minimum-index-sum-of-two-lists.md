---
title: "599. 两个列表的最小索引总和"
problem_id: "599"
slug: "minimum-index-sum-of-two-lists"
difficulty: "简单"
category: "哈希表"
tags: ["数组", "哈希表", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-index-sum-of-two-lists/"
generated: "2026-12-05"
---

# 599. 两个列表的最小索引总和

> **难度**：简单　**主题**：数组 · 哈希表 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-index-sum-of-two-lists/)

## 一、题意与约束

给定两个字符串数组 `list1` 和 `list2`，找到 <strong>索引和最小的公共字符串</strong>。

<strong>公共字符串</strong> 是同时出现在 `list1` 和 `list2` 中的字符串。

具有 <strong>最小索引和的公共字符串</strong> 是指，如果它在 `list1[i]` 和 `list2[j]` 中出现，那么 `i + j` 应该是所有其他 <strong>公共字符串</strong> 中的最小值。

返回所有 <strong>具有最小索引和的公共字符串</strong>。以 <strong>任何顺序</strong> 返回答案。

<strong>示例 1:</strong>

```
输入: list1 = ["Shogun", "Tapioca Express", "Burger King", "KFC"]，list2 = ["Piatti", "The Grill at Torrey Pines", "Hungry Hunter Steakhouse", "Shogun"]
输出: ["Shogun"]
解释: 唯一的公共字符串是 “Shogun”。
```

<strong>示例 2:</strong>

```
输入:list1 = ["Shogun", "Tapioca Express", "Burger King", "KFC"]，list2 = ["KFC", "Shogun", "Burger King"]
输出: ["Shogun"]
解释: 具有最小索引和的公共字符串是 “Shogun”，它有最小的索引和 = (0 + 1) = 1。
```

<strong>示例 3：</strong>

```
输入：list1 = ["happy","sad","good"], list2 = ["sad","happy","good"]
输出：["sad","happy"]
解释：有三个公共字符串：
"happy" 索引和 = (0 + 1) = 1.
"sad" 索引和 = (1 + 0) = 1.
"good" 索引和 = (2 + 2) = 4.
最小索引和的字符串是 "sad" 和 "happy"。
```

<strong>提示:</strong>

- `1 <= list1.length, list2.length <= 1000`

- `1 <= list1[i].length, list2[i].length <= 30` 

- `list1[i]` 和 `list2[i]` 由空格 `' '` 和英文字母组成。

- `list1` 的所有字符串都是 <strong>唯一</strong> 的。

- `list2` 中的所有字符串都是 <strong>唯一</strong> 的。

## 二、思考过程

先抓住题目的对象与目标：**两个列表的最小索引总和**。它被标记为「数组、哈希表、字符串」，难度为「简单」。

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
    def findRestaurant(self, list1: list, list2: list) -> list:
        d = {v: i for i, v in enumerate(list2)}
        best = float('inf')
        res = []
        for i, v in enumerate(list1):
            if v in d:
                s = i + d[v]
                if s < best:
                    best = s
                    res = [v]
                elif s == best:
                    res.append(v)
        return res
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 3 行：`d = {v: i for i, v in enumerate(list2)}` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 14 行 `return res` |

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
    A["读题：两个列表的最小索引总和"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

