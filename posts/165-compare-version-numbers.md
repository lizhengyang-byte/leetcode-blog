---
title: "165. 比较版本号"
problem_id: "165"
slug: "compare-version-numbers"
difficulty: "中等"
category: "字符串"
tags: ["双指针", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/compare-version-numbers/"
generated: "2026-12-05"
---

# 165. 比较版本号

> **难度**：中等　**主题**：双指针 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/compare-version-numbers/)

## 一、题意与约束

给你两个 <strong>版本号字符串</strong> `version1` 和 `version2` ，请你比较它们。版本号由被点 `'.'` 分开的修订号组成。<strong>修订号的值</strong> 是它 <strong>转换为整数</strong> 并忽略前导零。

比较版本号时，请按 <strong>从左到右的顺序</strong> 依次比较它们的修订号。如果其中一个版本字符串的修订号较少，则将缺失的修订号视为 `0`。

返回规则如下：

- 如果 `version1<version2` 返回 `-1`，

- 如果 `version1>version2` 返回 `1`，

- 除此之外返回 `0`。

<strong>示例 1：</strong>

<strong>输入：</strong>version1 = "1.2", version2 = "1.10"

<strong>输出：</strong>-1

<strong>解释：</strong>

version1 的第二个修订号为 "2"，version2 的第二个修订号为 "10"：2 < 10，所以 version1 < version2。

<strong>示例 2：</strong>

<strong>输入：</strong>version1 = "1.01", version2 = "1.001"

<strong>输出：</strong>0

<strong>解释：</strong>

忽略前导零，"01" 和 "001" 都代表相同的整数 "1"。

<strong>示例 3：</strong>

<strong>输入：</strong>version1 = "1.0", version2 = "1.0.0.0"

<strong>输出：</strong>0

<strong>解释：</strong>

version1 有更少的修订号，每个缺失的修订号按 "0" 处理。

<strong>提示：</strong>

- `1 <= version1.length, version2.length <= 500`

- `version1` 和 `version2` 仅包含数字和 `'.'`

- `version1` 和 `version2` 都是 <strong>有效版本号</strong>

- `version1` 和 `version2` 的所有修订号都可以存储在 <strong>32 位整数</strong> 中

## 二、思考过程

先抓住题目的对象与目标：**比较版本号**。它被标记为「双指针、字符串」，难度为「中等」。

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
    def compareVersion(self, version1: str, version2: str) -> int:
        a = version1.split('.')
        b = version2.split('.')
        n = max(len(a), len(b))
        for i in range(n):
            x = int(a[i]) if i < len(a) else 0
            y = int(b[i]) if i < len(b) else 0
            if x > y:
                return 1
            if x < y:
                return -1
        return 0

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`for i in range(n):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return 1`；第 12 行 `return -1` |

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
    A["读题：比较版本号"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

