---
title: "3008. 找出数组中的美丽下标 II"
problem_id: "3008"
slug: "find-beautiful-indices-in-the-given-array-ii"
difficulty: "困难"
category: "二分查找"
tags: ["双指针", "字符串", "二分查找", "String Matching", "哈希函数", "滚动哈希", "KMP 算法", "Boyer–Moore 算法", "扩展 KMP"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-beautiful-indices-in-the-given-array-ii/"
generated: "2026-12-05"
---

# 3008. 找出数组中的美丽下标 II

> **难度**：困难　**主题**：双指针 · 字符串 · 二分查找 · String Matching · 哈希函数 · 滚动哈希 · KMP 算法 · Boyer–Moore 算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-beautiful-indices-in-the-given-array-ii/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的字符串 `s` 、字符串 `a` 、字符串 `b` 和一个整数 `k` 。

如果下标 `i` 满足以下条件，则认为它是一个 <strong>美丽下标</strong> ：

- `0 <= i <= s.length - a.length`

- `s[i..(i + a.length - 1)] == a`

- 存在下标 `j` 使得：

- `0 <= j <= s.length - b.length`

- `s[j..(j + b.length - 1)] == b`

- `|j - i| <= k`

以数组形式按<strong>从小到大排序</strong>返回美丽下标。

<strong>示例 1：</strong>

```
输入：s = "isawsquirrelnearmysquirrelhouseohmy", a = "my", b = "squirrel", k = 15
输出：[16,33]
解释：存在 2 个美丽下标：[16,33]。
- 下标 16 是美丽下标，因为 s[16..17] == "my" ，且存在下标 4 ，满足 s[4..11] == "squirrel" 且 |16 - 4| <= 15 。
- 下标 33 是美丽下标，因为 s[33..34] == "my" ，且存在下标 18 ，满足 s[18..25] == "squirrel" 且 |33 - 18| <= 15 。
因此返回 [16,33] 作为结果。
```

<strong>示例 2：</strong>

```
输入：s = "abcd", a = "a", b = "a", k = 4
输出：[0]
解释：存在 1 个美丽下标：[0]。
- 下标 0 是美丽下标，因为 s[0..0] == "a" ，且存在下标 0 ，满足 s[0..0] == "a" 且 |0 - 0| <= 4 。
因此返回 [0] 作为结果。
```

<strong>提示：</strong>

- `1 <= k <= s.length <= 5 * 10⁵`

- `1 <= a.length, b.length <= 5 * 10⁵`

- `s`、`a`、和 `b` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**找出数组中的美丽下标 II**。它被标记为「双指针、字符串、二分查找、String Matching」，难度为「困难」。

第一层思考：答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **二分查找**。形式化建模如下：

设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。

![二分查找结构示意图](../assets/diagrams/binary.svg)

*图：区间折半：每轮排除一半候选。*

## 四、算法设计

1. 确定单调谓词
2. 设定闭/半开区间
3. 循环折半并保持不变量
4. 返回边界答案

## 五、代码实现

```python3

class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        import bisect
        def occurrences(pat):
            m = len(pat)
            if m > len(s):
                return []
            pi = [0] * m
            for i in range(1, m):
                j = pi[i - 1]
                while j and pat[i] != pat[j]:
                    j = pi[j - 1]
                if pat[i] == pat[j]:
                    j += 1
                pi[i] = j
            res = []
            j = 0
            for i, ch in enumerate(s):
                while j and ch != pat[j]:
                    j = pi[j - 1]
                if ch == pat[j]:
                    j += 1
                if j == m:
                    res.append(i - m + 1)
                    j = pi[j - 1]
            return res
        A = occurrences(a)
        B = occurrences(b)
        out = []
        for i in A:
            pos = bisect.bisect_left(B, i - k)
            if pos < len(B) and B[pos] <= i + k:
                out.append(i)
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 10 行：`for i in range(1, m):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return []`；第 27 行 `return res` |

代码的骨架是“维护 二分查找 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。

## 八、复杂度分析

- **时间**：O(log n) 量级（每次把候选区间折半）
- **空间**：O(1) 或 O(log n)（取决于是否保留辅助数组）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 区间取闭还是半开
- `mid` 是否可能死循环
- 谓词等号边界

## 十、算法地图

```mermaid
flowchart LR
    A["读题：找出数组中的美丽下标 II"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

