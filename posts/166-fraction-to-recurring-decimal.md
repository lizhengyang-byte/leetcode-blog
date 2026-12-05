---
title: "166. 分数到小数"
problem_id: "166"
slug: "fraction-to-recurring-decimal"
difficulty: "中等"
category: "哈希表"
tags: ["哈希表", "数学", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/fraction-to-recurring-decimal/"
generated: "2026-12-05"
---

# 166. 分数到小数

> **难度**：中等　**主题**：哈希表 · 数学 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/fraction-to-recurring-decimal/)

## 一、题意与约束

给定两个整数，分别表示分数的分子 `numerator` 和分母 `denominator`，以 <strong>字符串形式返回小数</strong> 。

如果小数部分为循环小数，则将循环的部分括在括号内。

如果存在多个答案，只需返回 <strong>任意一个</strong> 。

对于所有给定的输入，<strong>保证</strong> 答案字符串的长度小于 `10⁴` 。

<strong>注意</strong>，如果分数可以表示为有限长度的字符串，则 <strong>必须</strong> 返回它。

<strong>示例 1：</strong>

```
输入：numerator = 1, denominator = 2
输出："0.5"
```

<strong>示例 2：</strong>

```
输入：numerator = 2, denominator = 1
输出："2"
```

<strong>示例 3：</strong>

```
输入：numerator = 4, denominator = 333
输出："0.(012)"
```

<strong>提示：</strong>

- `-2³¹<= numerator, denominator <= 2³¹- 1`

- `denominator != 0`

## 二、思考过程

先抓住题目的对象与目标：**分数到小数**。它被标记为「哈希表、数学、字符串」，难度为「中等」。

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
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return '0'
        sign = '-' if (numerator < 0) != (denominator < 0) else ''
        n, d = abs(numerator), abs(denominator)
        integer = n // d
        rem = n % d
        if rem == 0:
            return sign + str(integer)
        parts = [sign + str(integer) + '.']
        seen = {}
        while rem:
            if rem in seen:
                parts.insert(seen[rem], '(')
                parts.append(')')
                break
            seen[rem] = len(parts)
            rem *= 10
            parts.append(str(rem // d))
            rem %= d
        return ''.join(parts)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 13 行：`while rem:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 4 行 `return '0'`；第 10 行 `return sign + str(integer)` |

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
    A["读题：分数到小数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

