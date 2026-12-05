---
title: "1807. 替换字符串中的括号内容"
problem_id: "1807"
slug: "evaluate-the-bracket-pairs-of-a-string"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/evaluate-the-bracket-pairs-of-a-string/"
generated: "2026-12-05"
---

# 1807. 替换字符串中的括号内容

> **难度**：中等　**主题**：数组 · 哈希表 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/evaluate-the-bracket-pairs-of-a-string/)

## 一、题意与约束

给你一个字符串 `s` ，它包含一些括号对，每个括号中包含一个 <strong>非空</strong> 的键。

- 比方说，字符串 `"(name)is(age)yearsold"` 中，有 <strong>两个</strong> 括号对，分别包含键 `"name"` 和 `"age"` 。

你知道许多键对应的值，这些关系由二维字符串数组 `knowledge` 表示，其中 `knowledge[i] = [key<sub>i</sub>, value<sub>i</sub>]` ，表示键 `key<sub>i</sub>` 对应的值为 `value<sub>i</sub>`<sub></sub>。

你需要替换 <strong>所有</strong> 的括号对。当你替换一个括号对，且它包含的键为 `key<sub>i</sub>` 时，你需要：

- 将 `key<sub>i</sub>` 和括号用对应的值 `value<sub>i</sub>` 替换。

- 如果从 `knowledge` 中无法得知某个键对应的值，你需要将 `key<sub>i</sub>` 和括号用问号 `"?"` 替换（不需要引号）。

`knowledge` 中每个键最多只会出现一次。`s` 中不会有嵌套的括号。

请你返回替换 <strong>所有</strong> 括号对后的结果字符串。

<strong>示例 1：</strong>

```
输入：s = "(name)is(age)yearsold", knowledge = [["name","bob"],["age","two"]]
输出："bobistwoyearsold"
解释：
键 "name" 对应的值为 "bob" ，所以将 "(name)" 替换为 "bob" 。
键 "age" 对应的值为 "two" ，所以将 "(age)" 替换为 "two" 。
```

<strong>示例 2：</strong>

```
输入：s = "hi(name)", knowledge = [["a","b"]]
输出："hi?"
解释：由于不知道键 "name" 对应的值，所以用 "?" 替换 "(name)" 。
```

<strong>示例 3：</strong>

```
输入：s = "(a)(a)(a)aaa", knowledge = [["a","yes"]]
输出："yesyesyesaaa"
解释：相同的键在 s 中可能会出现多次。
键 "a" 对应的值为 "yes" ，所以将所有的 "(a)" 替换为 "yes" 。
注意，不在括号里的 "a" 不需要被替换。
```

<strong>提示：</strong>

- `1 <= s.length <= 10⁵`

- `0 <= knowledge.length <= 10⁵`

- `knowledge[i].length == 2`

- `1 <= key<sub>i</sub>.length, value<sub>i</sub>.length <= 10`

- `s` 只包含小写英文字母和圆括号 `'('` 和 `')'` 。

- `s` 中每一个左圆括号 `'('` 都有对应的右圆括号 `')'` 。

- `s` 中每对括号内的键都不会为空。

- `s` 中不会有嵌套括号对。

- `key<sub>i</sub>` 和 `value<sub>i</sub>` 只包含小写英文字母。

- `knowledge` 中的 `key<sub>i</sub>` 不会重复。

## 二、思考过程

先抓住题目的对象与目标：**替换字符串中的括号内容**。它被标记为「数组、哈希表、字符串」，难度为「中等」。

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
    def evaluate(self, s, knowledge):
        kmap = dict(knowledge)
        res = []
        i = 0
        while i < len(s):
            if s[i] == "(":
                j = s.index(")", i)
                key = s[i + 1:j]
                res.append(kmap.get(key, "?"))
                i = j + 1
            else:
                res.append(s[i])
                i += 1
        return "".join(res)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`while i < len(s):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 15 行 `return "".join(res)` |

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
    A["读题：替换字符串中的括号内容"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

