---
title: "2014. 重复 K 次的最长子序列"
problem_id: "2014"
slug: "longest-subsequence-repeated-k-times"
difficulty: "困难"
category: "哈希表"
tags: ["哈希表", "双指针", "字符串", "回溯", "计数", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/longest-subsequence-repeated-k-times/"
generated: "2026-12-05"
---

# 2014. 重复 K 次的最长子序列

> **难度**：困难　**主题**：哈希表 · 双指针 · 字符串 · 回溯 · 计数 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/longest-subsequence-repeated-k-times/)

## 一、题意与约束

给你一个长度为 `n` 的字符串 `s` ，和一个整数 `k` 。请你找出字符串 `s` 中 <strong>重复</strong> `k` 次的 <strong>最长子序列</strong> 。

<strong>子序列</strong> 是由其他字符串删除某些（或不删除）字符派生而来的一个字符串。

如果 `seq * k` 是 `s` 的一个子序列，其中 `seq * k` 表示一个由 `seq` 串联 `k` 次构造的字符串，那么就称 `seq`<strong></strong>是字符串 `s` 中一个 <strong>重复`k`次</strong> 的子序列。

- 举个例子，`"bba"` 是字符串 `"bababcba"` 中的一个重复 `2` 次的子序列，因为字符串 `"bbabba"` 是由 `"bba"` 串联 `2` 次构造的，而 `"bbabba"` 是字符串 `"bababcba"` 的一个子序列。

返回字符串 `s` 中 <strong>重复 k 次的最长子序列</strong> 。如果存在多个满足的子序列，则返回 <strong>字典序最大</strong> 的那个。如果不存在这样的子序列，返回一个 <strong>空</strong> 字符串。

<strong>示例 1：</strong>

![example 1](https://assets.leetcode.com/uploads/2021/08/30/longest-subsequence-repeat-k-times.png)

```
输入：s = "letsleetcode", k = 2
输出："let"
解释：存在两个最长子序列重复 2 次：let" 和 "ete" 。
"let" 是其中字典序最大的一个。
```

<strong>示例 2：</strong>

```
输入：s = "bb", k = 2
输出："b"
解释：重复 2 次的最长子序列是 "b" 。
```

<strong>示例 3：</strong>

```
输入：s = "ab", k = 2
输出：""
解释：不存在重复 2 次的最长子序列。返回空字符串。
```

<strong>提示：</strong>

- `n == s.length`

- `2 <= k <= 2000`

- `2 <= n < min(2001, k * 8)`

- `s` 由小写英文字母组成

## 二、思考过程

先抓住题目的对象与目标：**重复 K 次的最长子序列**。它被标记为「哈希表、双指针、字符串、回溯」，难度为「困难」。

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
from collections import deque, Counter
class Solution:
    def longestSubsequenceRepeatedK(self, s, k):
        cnt=Counter(s)
        maxlen=sum(v//k for v in cnt.values())
        chars=sorted([c for c,v in cnt.items() if v>=k], reverse=True)
        def ok(t):
            need=t*k; i=0
            for ch in s:
                if ch==need[i]:
                    i+=1
                    if i==len(need): return True
            return False
        best=''; q=deque([''])
        while q:
            cur=q.popleft()
            for c in chars:
                nxt=cur+c
                if len(nxt)>maxlen: continue
                if ok(nxt):
                    if len(nxt)>len(best) or (len(nxt)==len(best) and nxt>best): best=nxt
                    q.append(nxt)
        return best
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 5 行：`maxlen=sum(v//k for v in cnt.values())` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 队列控制搜索顺序 |
| 返回 | 第 12 行 `if i==len(need): return True`；第 13 行 `return False` |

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
    A["读题：重复 K 次的最长子序列"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

