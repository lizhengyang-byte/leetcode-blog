---
title: "1286. 字母组合迭代器"
problem_id: "1286"
slug: "iterator-for-combination"
difficulty: "中等"
category: "字符串"
tags: ["设计", "字符串", "回溯", "迭代器"]
language: "Python 3"
source: "https://leetcode.cn/problems/iterator-for-combination/"
generated: "2026-12-05"
---

# 1286. 字母组合迭代器

> **难度**：中等　**主题**：设计 · 字符串 · 回溯 · 迭代器　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/iterator-for-combination/)

## 一、题意与约束

请你设计一个迭代器类 `CombinationIterator` ，包括以下内容：

- `CombinationIterator(string characters, int combinationLength)` 一个构造函数，输入参数包括：用一个 <strong>有序且字符唯一</strong>的字符串 `characters`（该字符串只包含小写英文字母）和一个数字 `combinationLength` 。

- 函数 <em>`next()`</em>，按 <strong>字典序</strong>返回长度为 `combinationLength` 的下一个字母组合。

- 函数 <em>`hasNext()`</em>，只有存在长度为 `combinationLength` 的下一个字母组合时，才返回 `true`

<strong>示例 1：</strong>

```
输入:
["CombinationIterator", "next", "hasNext", "next", "hasNext", "next", "hasNext"]
[["abc", 2], [], [], [], [], [], []]
输出：
[null, "ab", true, "ac", true, "bc", false]
解释：
CombinationIterator iterator = new CombinationIterator("abc", 2); // 创建迭代器 iterator
iterator.next(); // 返回 "ab"
iterator.hasNext(); // 返回 true
iterator.next(); // 返回 "ac"
iterator.hasNext(); // 返回 true
iterator.next(); // 返回 "bc"
iterator.hasNext(); // 返回 false
```

<strong>提示：</strong>

- `1 <= combinationLength <= characters.length <= 15`

- `characters` 中每个字符都 <strong>不同</strong>

- 每组测试数据最多对 `next` 和 `hasNext` 调用 `10⁴`次

- 题目保证每次调用函数 `next` 时都存在下一个字母组合。

## 二、思考过程

先抓住题目的对象与目标：**字母组合迭代器**。它被标记为「设计、字符串、回溯、迭代器」，难度为「中等」。

第一层思考：字符串问题的核心是“前缀/后缀/模式”的复用。哈希、KMP、字典树或后缀结构都是把重复比较压缩成可复用的信息。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **字符串**。形式化建模如下：

字符串 $s=s_0s_1\cdots s_{n-1}$ 的前缀函数定义为
$$\pi[i]=\max\lbrace k<i: s[0..k-1]=s[i-k+1..i]\rbrace.$$
它刻画“既是前缀又是后缀”的最长长度，使模式匹配在均摊 $O(n)$ 内完成。

![字符串结构示意图](../assets/diagrams/string.svg)

*图：前缀复用：预处理模式，文本指针不回溯。*

## 四、算法设计

1. 确定前缀/模式结构
2. 预处理哈希或前缀函数
3. 线性扫描匹配
4. 汇总匹配位置

## 五、代码实现

```python3
class CombinationIterator:
    def __init__(self, characters, combinationLength):
        import itertools
        self.combs = [''.join(c) for c in itertools.combinations(characters, combinationLength)]
        self.idx = 0

    def next(self):
        v = self.combs[self.idx]
        self.idx += 1
        return v

    def hasNext(self):
        return self.idx < len(self.combs)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`self.combs = [''.join(c) for c in itertools.combinations(characters, combinationLength)]` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return v`；第 13 行 `return self.idx < len(self.combs)` |

代码的骨架是“维护 字符串 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀函数保持“最长真前缀等于后缀”的定义；失配时沿 border 链回退不会跳过可行长度。

## 八、复杂度分析

- **时间**：O(n)（一次扫描）或 O(n log n)
- **空间**：O(n)（前缀/后缀结构）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空串
- 大小写与字符集
- 前缀函数下标偏移

## 十、算法地图

```mermaid
flowchart LR
    A["读题：字母组合迭代器"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

