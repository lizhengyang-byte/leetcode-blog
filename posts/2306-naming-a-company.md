---
title: "2306. 公司命名"
problem_id: "2306"
slug: "naming-a-company"
difficulty: "困难"
category: "哈希表"
tags: ["位运算", "数组", "哈希表", "字符串", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/naming-a-company/"
generated: "2026-12-05"
---

# 2306. 公司命名

> **难度**：困难　**主题**：位运算 · 数组 · 哈希表 · 字符串 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/naming-a-company/)

## 一、题意与约束

给你一个字符串数组 `ideas` 表示在公司命名过程中使用的名字列表。公司命名流程如下：

- 从 `ideas` 中选择 2 个 <strong>不同</strong> 名字，称为 `idea<sub>A</sub>` 和 `idea<sub>B</sub>` 。

- 交换 `idea<sub>A</sub>` 和 `idea<sub>B</sub>` 的首字母。

- 如果得到的两个新名字 <strong>都</strong> 不在 `ideas` 中，那么 `idea<sub>A</sub>idea<sub>B</sub>`（<strong>串联</strong> `idea<sub>A</sub>` 和 `idea<sub>B</sub>` ，中间用一个空格分隔）是一个有效的公司名字。

- 否则，不是一个有效的名字。

返回 <strong>不同</strong> 且有效的公司名字的数目。

<strong>示例 1：</strong>

```
输入：ideas = ["coffee","donuts","time","toffee"]
输出：6
解释：下面列出一些有效的选择方案：
- ("coffee", "donuts")：对应的公司名字是 "doffee conuts" 。
- ("donuts", "coffee")：对应的公司名字是 "conuts doffee" 。
- ("donuts", "time")：对应的公司名字是 "tonuts dime" 。
- ("donuts", "toffee")：对应的公司名字是 "tonuts doffee" 。
- ("time", "donuts")：对应的公司名字是 "dime tonuts" 。
- ("toffee", "donuts")：对应的公司名字是 "doffee tonuts" 。
因此，总共有 6 个不同的公司名字。

下面列出一些无效的选择方案：
- ("coffee", "time")：在原数组中存在交换后形成的名字 "toffee" 。
- ("time", "toffee")：在原数组中存在交换后形成的两个名字。
- ("coffee", "toffee")：在原数组中存在交换后形成的两个名字。
```

<strong>示例 2：</strong>

```
输入：ideas = ["lack","back"]
输出：0
解释：不存在有效的选择方案。因此，返回 0 。
```

<strong>提示：</strong>

- `2 <= ideas.length <= 5 * 10⁴`

- `1 <= ideas[i].length <= 10`

- `ideas[i]` 由小写英文字母组成

- `ideas` 中的所有字符串 <strong>互不相同</strong>

## 二、思考过程

先抓住题目的对象与目标：**公司命名**。它被标记为「位运算、数组、哈希表、字符串」，难度为「困难」。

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
    def distinctNames(self, ideas: list[str]) -> int:
        groups = {}
        for w in ideas:
            c = w[0]
            if c in groups:
                groups[c].add(w[1:])
            else:
                groups[c] = {w[1:]}
        ans = 0
        ks = list(groups.keys())
        for i in range(len(ks)):
            a = groups[ks[i]]
            la = len(a)
            for j in range(i + 1, len(ks)):
                b = groups[ks[j]]
                lb = len(b)
                common = len(a & b)
                ans += 2 * (la - common) * (lb - common)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for w in ideas:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 21 行 `return ans` |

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
    A["读题：公司命名"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

