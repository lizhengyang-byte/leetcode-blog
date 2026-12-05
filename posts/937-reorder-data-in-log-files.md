---
title: "937. 重新排列日志文件"
problem_id: "937"
slug: "reorder-data-in-log-files"
difficulty: "中等"
category: "字符串"
tags: ["数组", "字符串", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/reorder-data-in-log-files/"
generated: "2026-12-05"
---

# 937. 重新排列日志文件

> **难度**：中等　**主题**：数组 · 字符串 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/reorder-data-in-log-files/)

## 一、题意与约束

给你一个日志数组 `logs`。每条日志都是以空格分隔的字串，其第一个字为字母与数字混合的<em></em><strong>标识符</strong>。

有两种不同类型的日志：

- <strong>字母日志</strong>：除标识符之外，所有字均由小写字母组成

- <strong>数字日志</strong>：除标识符之外，所有字均由数字组成

请按下述规则将日志重新排序：

- 所有 <strong>字母日志</strong> 都排在 <strong>数字日志</strong> 之前。

- <strong>字母日志</strong> 在内容不同时，忽略标识符后，按内容 <strong>字典顺序</strong> 排序；在内容相同时，按标识符排序。

- <strong>数字日志</strong> 应该保留原来的相对顺序。

返回日志的 <strong>最终</strong> 顺序。

<strong>示例 1：</strong>

```
输入：logs = ["dig1 8 1 5 1","let1 art can","dig2 3 6","let2 own kit dig","let3 art zero"]
输出：["let1 art can","let3 art zero","let2 own kit dig","dig1 8 1 5 1","dig2 3 6"]
解释：
字母日志的内容都不同，所以顺序为 "art can", "art zero", "own kit dig" 。
数字日志保留原来的相对顺序 "dig1 8 1 5 1", "dig2 3 6" 。
```

<strong>示例 2：</strong>

```
输入：logs = ["a1 9 2 3 1","g1 act car","zo4 4 7","ab1 off key dog","a8 act zoo"]
输出：["g1 act car","a8 act zoo","ab1 off key dog","a1 9 2 3 1","zo4 4 7"]
```

<strong>提示：</strong>

- `1 <= logs.length <= 100`

- `3 <= logs[i].length <= 100`

- `logs[i]` 中，字与字之间都用 <strong>单个</strong> 空格分隔

- 题目数据保证 `logs[i]` 都有一个标识符，并且在标识符之后至少存在一个字

## 二、思考过程

先抓住题目的对象与目标：**重新排列日志文件**。它被标记为「数组、字符串、排序」，难度为「中等」。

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
    def reorderLogFiles(self, logs):
        digits = []; letters = []
        for log in logs:
            parts = log.split(' ', 1)
            if parts[1][0].isdigit():
                digits.append(log)
            else:
                letters.append((parts[1], parts[0], log))
        letters.sort()
        return [x[2] for x in letters] + digits

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for log in logs:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return [x[2] for x in letters] + digits` |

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
    A["读题：重新排列日志文件"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

