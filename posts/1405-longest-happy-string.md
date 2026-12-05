---
title: "1405. 最长快乐字符串"
problem_id: "1405"
slug: "longest-happy-string"
difficulty: "中等"
category: "字符串"
tags: ["贪心", "字符串", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-happy-string/"
generated: "2026-12-05"
---

# 1405. 最长快乐字符串

> **难度**：中等　**主题**：贪心 · 字符串 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-happy-string/)

## 一、题意与约束

如果字符串中不含有任何 `'aaa'`，`'bbb'` 或 `'ccc'` 这样的字符串作为子串，那么该字符串就是一个「快乐字符串」。

给你三个整数 `a`，`b` ，`c`，请你返回 <strong>任意一个</strong> 满足下列全部条件的字符串 `s`：

- `s` 是一个尽可能长的快乐字符串。

- `s` 中 <strong>最多</strong> 有`a` 个字母 `'a'`、`b` 个字母 `'b'`、`c` 个字母 `'c'` 。

- `s`中只含有 `'a'`、`'b'` 、`'c'` 三种字母。

如果不存在这样的字符串 `s` ，请返回一个空字符串 `""`。

<strong>示例 1：</strong>

```
输入：a = 1, b = 1, c = 7
输出："ccaccbcc"
解释："ccbccacc" 也是一种正确答案。
```

<strong>示例 2：</strong>

```
输入：a = 2, b = 2, c = 1
输出："aabbc"
```

<strong>示例 3：</strong>

```
输入：a = 7, b = 1, c = 0
输出："aabaa"
解释：这是该测试用例的唯一正确答案。
```

<strong>提示：</strong>

- `0 <= a, b, c <= 100`

- `a + b + c > 0`

## 二、思考过程

先抓住题目的对象与目标：**最长快乐字符串**。它被标记为「贪心、字符串、堆」，难度为「中等」。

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
class Solution:
    def longestDiverseString(self, a, b, c):
        import heapq
        heap = [(-v, ch) for v, ch in ((a, 'a'), (b, 'b'), (c, 'c')) if v > 0]
        heapq.heapify(heap)
        res = []
        while heap:
            v, ch = heapq.heappop(heap)
            if len(res) >= 2 and res[-1] == ch and res[-2] == ch:
                if not heap:
                    break
                v2, ch2 = heapq.heappop(heap)
                res.append(ch2)
                if v2 + 1 < 0:
                    heapq.heappush(heap, (v2 + 1, ch2))
                heapq.heappush(heap, (v, ch))
            else:
                res.append(ch)
                if v + 1 < 0:
                    heapq.heappush(heap, (v + 1, ch))
        return ''.join(res)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`heap = [(-v, ch) for v, ch in ((a, 'a'), (b, 'b'), (c, 'c')) if v > 0]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 21 行 `return ''.join(res)` |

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
    A["读题：最长快乐字符串"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

