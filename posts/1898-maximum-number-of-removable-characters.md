---
title: "1898. 可移除字符的最大数目"
problem_id: "1898"
slug: "maximum-number-of-removable-characters"
difficulty: "中等"
category: "二分查找"
tags: ["数组", "双指针", "字符串", "二分查找"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-number-of-removable-characters/"
generated: "2026-12-05"
---

# 1898. 可移除字符的最大数目

> **难度**：中等　**主题**：数组 · 双指针 · 字符串 · 二分查找　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-number-of-removable-characters/)

## 一、题意与约束

给你两个字符串 `s` 和 `p` ，其中 `p` 是 `s` 的一个 <strong>子序列</strong> 。同时，给你一个元素 <strong>互不相同</strong> 且下标 <strong>从 0 开始</strong> 计数的整数数组 `removable` ，该数组是 `s` 中下标的一个子集（`s` 的下标也 <strong>从 0 开始</strong> 计数）。

请你找出一个整数 `k`（`0 <= k <= removable.length`），选出 `removable` 中的 <strong>前</strong> `k` 个下标，然后从 `s` 中移除这些下标对应的 `k` 个字符。整数 `k` 需满足：在执行完上述步骤后， `p` 仍然是 `s` 的一个 <strong>子序列</strong> 。更正式的解释是，对于每个 `0 <= i < k` ，先标记出位于 `s[removable[i]]` 的字符，接着移除所有标记过的字符，然后检查 `p` 是否仍然是 `s` 的一个子序列。

返回你可以找出的 <strong>最大</strong><em></em>`k`<em></em>，满足在移除字符后<em></em>`p`<em></em>仍然是 `s` 的一个子序列。

字符串的一个 <strong>子序列</strong> 是一个由原字符串生成的新字符串，生成过程中可能会移除原字符串中的一些字符（也可能不移除）但不改变剩余字符之间的相对顺序。

<strong>示例 1：</strong>

```
输入：s = "abcacb", p = "ab", removable = [3,1,0]
输出：2
解释：在移除下标 3 和 1 对应的字符后，"abcacb" 变成 "accb" 。
"ab" 是 "accb" 的一个子序列。
如果移除下标 3、1 和 0 对应的字符后，"abcacb" 变成 "ccb" ，那么 "ab" 就不再是 s 的一个子序列。
因此，最大的 k 是 2 。
```

<strong>示例 2：</strong>

```
输入：s = "abcbddddd", p = "abcd", removable = [3,2,1,4,5,6]
输出：1
解释：在移除下标 3 对应的字符后，"abcbddddd" 变成 "abcddddd" 。
"abcd" 是 "abcddddd" 的一个子序列。
```

<strong>示例 3：</strong>

```
输入：s = "abcab", p = "abc", removable = [0,1,2,3,4]
输出：0
解释：如果移除数组 removable 的第一个下标，"abc" 就不再是 s 的一个子序列。
```

<strong>提示：</strong>

- `1 <= p.length <= s.length <= 10⁵`

- `0 <= removable.length < s.length`

- `0 <= removable[i] < s.length`

- `p` 是 `s` 的一个 <strong>子字符串</strong>

- `s` 和 `p` 都由小写英文字母组成

- `removable` 中的元素 <strong>互不相同</strong>

## 二、思考过程

先抓住题目的对象与目标：**可移除字符的最大数目**。它被标记为「数组、双指针、字符串、二分查找」，难度为「中等」。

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
    def maximumRemovals(self, s, p, removable):
        def ok(k):
            removed=[False]*len(s)
            for idx in removable[:k]: removed[idx]=True
            j=0
            for i,ch in enumerate(s):
                if removed[i]: continue
                if j<len(p) and ch==p[j]:
                    j+=1
            return j==len(p)
        lo,hi=0,len(removable)
        while lo<hi:
            mid=(lo+hi+1)//2
            if ok(mid): lo=mid
            else: hi=mid-1
        return lo
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for idx in removable[:k]: removed[idx]=True` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return j==len(p)`；第 17 行 `return lo` |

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
    A["读题：可移除字符的最大数目"] --> B["抽象：二分查找"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **二分查找** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

