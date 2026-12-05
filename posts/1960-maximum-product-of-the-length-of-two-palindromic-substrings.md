---
title: "1960. 两个回文子字符串长度的最大乘积"
problem_id: "1960"
slug: "maximum-product-of-the-length-of-two-palindromic-substrings"
difficulty: "困难"
category: "哈希表"
tags: ["双指针", "字符串", "Manacher 算法", "哈希函数", "滚动哈希", "Palindromic Tre"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-product-of-the-length-of-two-palindromic-substrings/"
generated: "2026-12-05"
---

# 1960. 两个回文子字符串长度的最大乘积

> **难度**：困难　**主题**：双指针 · 字符串 · Manacher 算法 · 哈希函数 · 滚动哈希 · Palindromic Tre　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-product-of-the-length-of-two-palindromic-substrings/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的字符串 `s` ，你需要找到两个 <strong>不重叠</strong><strong>的回文</strong>子字符串，它们的长度都必须为 <strong>奇数</strong> ，使得它们长度的乘积最大。

更正式地，你想要选择四个整数 `i` ，`j` ，`k` ，`l` ，使得 `0 <= i <= j < k <= l < s.length` ，且子字符串 `s[i...j]` 和 `s[k...l]` 都是回文串且长度为奇数。`s[i...j]` 表示下标从 `i` 到 `j` 且 <strong>包含</strong> 两端下标的子字符串。

请你返回两个不重叠回文子字符串长度的 <strong>最大</strong> 乘积。

<strong>回文字符串</strong> 指的是一个从前往后读和从后往前读一模一样的字符串。<strong>子字符串</strong> 指的是一个字符串中一段连续字符。

<strong>示例 1：</strong>

```
输入：s = "ababbb"
输出：9
解释：子字符串 "aba" 和 "bbb" 为奇数长度的回文串。乘积为 3 * 3 = 9 。
```

<strong>示例 2：</strong>

```
输入：s = "zaaaxbbby"
输出：9
解释：子字符串 "aaa" 和 "bbb" 为奇数长度的回文串。乘积为 3 * 3 = 9 。
```

<strong>提示：</strong>

- `2 <= s.length <= 10⁵`

- `s` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**两个回文子字符串长度的最大乘积**。它被标记为「双指针、字符串、Manacher 算法、哈希函数」，难度为「困难」。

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
    def maxProduct(self, s: str) -> int:
        import heapq
        n = len(s)
        d1 = [0] * n
        l = 0; r = -1
        for i in range(n):
            k = 1 if i > r else min(d1[l + r - i], r - i + 1)
            while i - k >= 0 and i + k < n and s[i - k] == s[i + k]:
                k += 1
            d1[i] = k
            if i + k - 1 > r:
                l = i - k + 1; r = i + k - 1
        # longest odd palindrome ending at e
        endbest = [0] * n
        heap = []
        for e in range(n):
            heapq.heappush(heap, (e, e + d1[e] - 1))
            while heap and heap[0][1] < e:
                heapq.heappop(heap)
            c = heap[0][0]
            endbest[e] = 2 * (e - c) + 1
        pref = [0] * n
        cur = 0
        for i in range(n):
            cur = max(cur, endbest[i])
            pref[i] = cur
        # longest odd palindrome starting at st
        startbest = [0] * n
        heap = []
        for st in range(n - 1, -1, -1):
            heapq.heappush(heap, (-st, st - d1[st] + 1))
            while heap and heap[0][1] > st:
                heapq.heappop(heap)
            c = -heap[0][0]
            startbest[st] = 2 * (c - st) + 1
        suff = [0] * n
        cur = 0
        for i in range(n - 1, -1, -1):
            cur = max(cur, startbest[i])
            suff[i] = cur
        ans = 0
        for p in range(n - 1):
            ans = max(ans, pref[p] * suff[p + 1])
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 7 行：`for i in range(n):` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 45 行 `return ans` |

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
    A["读题：两个回文子字符串长度的最大乘积"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

