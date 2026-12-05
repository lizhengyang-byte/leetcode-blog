---
title: "726. 原子的数量"
problem_id: "726"
slug: "number-of-atoms"
difficulty: "困难"
category: "哈希表"
tags: ["栈", "哈希表", "字符串", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-atoms/"
generated: "2026-12-05"
---

# 726. 原子的数量

> **难度**：困难　**主题**：栈 · 哈希表 · 字符串 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-atoms/)

## 一、题意与约束

给你一个字符串化学式 `formula` ，返回 <strong>每种原子的数量</strong> 。

原子总是以一个大写字母开始，接着跟随 0 个或任意个小写字母，表示原子的名字。

如果数量大于 1，原子后会跟着数字表示原子的数量。如果数量等于 1 则不会跟数字。

- 例如，`"H2O"` 和 `"H2O2"` 是可行的，但 `"H1O2"` 这个表达是不可行的。

两个化学式连在一起可以构成新的化学式。

- 例如 `"H2O2He3Mg4"` 也是化学式。

由括号括起的化学式并佐以数字（可选择性添加）也是化学式。

- 例如 `"(H2O2)"` 和 `"(H2O2)3"` 是化学式。

返回所有原子的数量，格式为：第一个（按字典序）原子的名字，跟着它的数量（如果数量大于 1），然后是第二个原子的名字（按字典序），跟着它的数量（如果数量大于 1），以此类推。

<strong>示例 1：</strong>

```
输入：formula = "H2O"
输出："H2O"
解释：原子的数量是 {'H': 2, 'O': 1}。
```

<strong>示例 2：</strong>

```
输入：formula = "Mg(OH)2"
输出："H2MgO2"
解释：原子的数量是 {'H': 2, 'Mg': 1, 'O': 2}。
```

<strong>示例 3：</strong>

```
输入：formula = "K4(ON(SO3)2)2"
输出："K4N2O14S4"
解释：原子的数量是 {'K': 4, 'N': 2, 'O': 14, 'S': 4}。
```

<strong>提示：</strong>

- `1 <= formula.length <= 1000`

- `formula` 由英文字母、数字、`'('` 和 `')'` 组成

- `formula` 总是有效的化学式

## 二、思考过程

先抓住题目的对象与目标：**原子的数量**。它被标记为「栈、哈希表、字符串、排序」，难度为「困难」。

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
    def countOfAtoms(self, formula: str) -> str:
        from collections import Counter
        i = 0
        n = len(formula)

        def parse():
            nonlocal i
            cnt = Counter()
            while i < n:
                if formula[i] == '(':
                    i += 1
                    sub = parse()
                    i += 1
                    num = 0
                    while i < n and formula[i].isdigit():
                        num = num*10 + int(formula[i])
                        i += 1
                    for k, v in sub.items():
                        cnt[k] += v * max(num, 1)
                elif formula[i] == ')':
                    return cnt
                else:
                    name = formula[i]
                    i += 1
                    while i < n and formula[i].islower():
                        name += formula[i]
                        i += 1
                    num = 0
                    while i < n and formula[i].isdigit():
                        num = num*10 + int(formula[i])
                        i += 1
                    cnt[name] += max(num, 1)
            return cnt

        c = parse()
        return ''.join(k + (str(c[k]) if c[k] > 1 else '') for k in sorted(c))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 10 行：`while i < n:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 22 行 `return cnt`；第 34 行 `return cnt` |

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
    A["读题：原子的数量"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

