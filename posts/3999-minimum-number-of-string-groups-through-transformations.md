---
title: "3999. 字符串变换后的最少分组数"
problem_id: "3999"
slug: "minimum-number-of-string-groups-through-transformations"
difficulty: "困难"
category: "哈希表"
tags: ["哈希表", "双指针", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-number-of-string-groups-through-transformations/"
generated: "2026-12-05"
---

# 3999. 字符串变换后的最少分组数

> **难度**：困难　**主题**：哈希表 · 双指针 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-number-of-string-groups-through-transformations/)

## 一、题意与约束

给你一个字符串数组 `words`。

定义对字符串 `s` 的一次<strong>变换</strong> 如下：

- 令 `E` 为 `s` 中位于偶数下标处字符组成的<strong>子序列</strong>。

- 令 `O` 为 `s` 中位于奇数下标处字符组成的<strong>子序列</strong>。

- 分别将 `E` 和 `O` 向右循环移动<strong>任意</strong> 个位置，移动次数可以为 0。

- 将移动后的 `E` 中的字符依次放回偶数下标，将移动后的 `O` 中的字符依次放回奇数下标，从而重新构造字符串。

如果一个字符串可以通过 <strong>一次</strong> 变换得到另一个字符串，则称这两个字符串 <strong>等价</strong> 。

将 `words` 划分为 <strong>最少</strong> 数量的组，并满足：

- 每个字符串<strong>恰好</strong>属于一个组。

- 同一组中的任意两个字符串都 <strong>等价</strong>。

返回一个整数，表示所需的 <strong>最少</strong> 分组数量。

<strong>子序列</strong> 是指通过删除一个序列中的某些元素或不删除任何元素，并且不改变剩余元素相对顺序后得到的序列。

<strong>示例 1：</strong>

<strong>输入：</strong> words = ["ntgwz","zwntg"]

<strong>输出：</strong> 1

<strong>解释：</strong>

- 对于 `"ntgwz"`，偶数下标字符组成的子序列为 `"ngz"`，奇数下标字符组成的子序列为 `"tw"`。

- 将 `"ngz"` 向右循环移动 1 位，得到 `"zng"`；将 `"tw"` 向右循环移动 1 位，得到 `"wt"`。

- 重新构造字符串后，得到 `"zwntg"`。

- 因此，这两个字符串等价，可以划分到同一组中。

<strong>示例 2：</strong>

<strong>输入：</strong> words = ["abc","cab","bac","acb","bca","cba"]

<strong>输出：</strong> 3

<strong>解释：</strong>

这些字符串可以划分为以下各组：

- `["abc","cba"]`

- `["cab","bac"]`

- `["acb","bca"]`

<strong>示例 3：</strong>

<strong>输入：</strong> words = ["leet","abb","bab","deed","edde","code","bba"]

<strong>输出：</strong> 5

<strong>解释：</strong>

这些字符串可以划分为以下各组：

- `["abb","bba"]`

- `["deed","edde"]`

- `["leet"]`

- `["bab"]`

- `["code"]`

每组中的任意两个字符串都等价。

<strong>提示：</strong>

- `1 <= words.length <= 10⁵`

- `1 <= words[i].length <= 5 * 10⁵`

- 所有 `words[i].length` 之和不超过 `5 * 10⁵`。

- `words[i]` 仅由小写英文字母组成。

## 二、思考过程

先抓住题目的对象与目标：**字符串变换后的最少分组数**。它被标记为「哈希表、双指针、字符串」，难度为「困难」。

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
    def minimumGroups(self, words: List[str]) -> int:
        def minrot(s):
            n = len(s)
            if n <= 1:
                return s
            ss = s + s
            i, j, k = 0, 1, 0
            while i < n and j < n and k < n:
                c1 = ss[i + k]
                c2 = ss[j + k]
                if c1 == c2:
                    k += 1
                    continue
                if c1 > c2:
                    i = i + k + 1
                else:
                    j = j + k + 1
                if i == j:
                    j += 1
                k = 0
            start = i if i < j else j
            return ss[start:start + n]

        seen = set()
        for w in words:
            e = w[0::2]
            o = w[1::2]
            key = (minrot(e), minrot(o))
            seen.add(key)
        return len(seen)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 10 行：`while i < n and j < n and k < n:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 7 行 `return s`；第 24 行 `return ss[start:start + n]` |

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
    A["读题：字符串变换后的最少分组数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

