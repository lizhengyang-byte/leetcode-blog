---
title: "1737. 满足三条件之一需改变的最少字符数"
problem_id: "1737"
slug: "change-minimum-characters-to-satisfy-one-of-three-conditions"
difficulty: "中等"
category: "哈希表"
tags: ["哈希表", "字符串", "计数", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/change-minimum-characters-to-satisfy-one-of-three-conditions/"
generated: "2026-12-05"
---

# 1737. 满足三条件之一需改变的最少字符数

> **难度**：中等　**主题**：哈希表 · 字符串 · 计数 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/change-minimum-characters-to-satisfy-one-of-three-conditions/)

## 一、题意与约束

给你两个字符串 `a` 和 `b` ，二者均由小写字母组成。一步操作中，你可以将 `a` 或 `b` 中的 <strong>任一字符</strong> 改变为 <strong>任一小写字母</strong> 。

操作的最终目标是满足下列三个条件 <strong>之一</strong> ：

- `a` 中的 <strong>每个字母</strong> 在字母表中 <strong>严格小于</strong> `b` 中的 <strong>每个字母</strong> 。

- `b` 中的 <strong>每个字母</strong> 在字母表中 <strong>严格小于</strong> `a` 中的 <strong>每个字母</strong> 。

- `a` 和 `b` <strong>都</strong> 由 <strong>同一个</strong> 字母组成。

返回达成目标所需的 <strong>最少</strong> 操作数<em>。</em>

<strong>示例 1：</strong>

```
输入：a = "aba", b = "caa"
输出：2
解释：满足每个条件的最佳方案分别是：
1) 将 b 变为 "ccc"，2 次操作，满足 a 中的每个字母都小于 b 中的每个字母；
2) 将 a 变为 "bbb" 并将 b 变为 "aaa"，3 次操作，满足 b 中的每个字母都小于 a 中的每个字母；
3) 将 a 变为 "aaa" 并将 b 变为 "aaa"，2 次操作，满足 a 和 b 由同一个字母组成。
最佳的方案只需要 2 次操作（满足条件 1 或者条件 3）。
```

<strong>示例 2：</strong>

```
输入：a = "dabadd", b = "cda"
输出：3
解释：满足条件 1 的最佳方案是将 b 变为 "eee" 。
```

<strong>提示：</strong>

- `1 <= a.length, b.length <= 10⁵`

- `a` 和 `b` 只由小写字母组成

## 二、思考过程

先抓住题目的对象与目标：**满足三条件之一需改变的最少字符数**。它被标记为「哈希表、字符串、计数、前缀和」，难度为「中等」。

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
    def minCharacters(self, a, b):
        from collections import Counter
        ca = Counter(a)
        cb = Counter(b)
        na, nb = len(a), len(b)
        best = na + nb
        for ch in range(97, 123):
            ch = chr(ch)
            best = min(best, na - ca.get(ch, 0) + nb - cb.get(ch, 0))
        for code in range(97, 122):
            ka = sum(v for k, v in ca.items() if ord(k) <= code)
            kb = sum(v for k, v in cb.items() if ord(k) > code)
            best = min(best, na - ka + nb - kb)
            ka2 = sum(v for k, v in ca.items() if ord(k) <= code)
            kb2 = sum(v for k, v in cb.items() if ord(k) > code)
            best = min(best, ka2 + kb2)
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 8 行：`for ch in range(97, 123):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 18 行 `return best` |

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
    A["读题：满足三条件之一需改变的最少字符数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

