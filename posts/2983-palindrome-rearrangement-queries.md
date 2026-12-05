---
title: "2983. 回文串重新排列查询"
problem_id: "2983"
slug: "palindrome-rearrangement-queries"
difficulty: "困难"
category: "哈希表"
tags: ["数组", "哈希表", "字符串", "前缀和"]
language: "Python 3"
source: "https://leetcode.cn/problems/palindrome-rearrangement-queries/"
generated: "2026-12-05"
---

# 2983. 回文串重新排列查询

> **难度**：困难　**主题**：数组 · 哈希表 · 字符串 · 前缀和　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/palindrome-rearrangement-queries/)

## 一、题意与约束

给你一个长度为 <strong>偶数</strong> `n` ，下标从 <strong>0</strong> 开始的字符串 `s` 。

同时给你一个下标从 <strong>0</strong> 开始的二维整数数组 `queries` ，其中 `queries[i] = [a<sub>i</sub>, b<sub>i</sub>, c<sub>i</sub>, d<sub>i</sub>]` 。

对于每个查询 `i` ，你需要执行以下操作：

- 将下标在范围 `0 <= a<sub>i</sub><= b<sub>i</sub>< n / 2` 内的 <strong>子字符串</strong> `s[a<sub>i</sub>:b<sub>i</sub>]` 中的字符重新排列。

- 将下标在范围 `n / 2 <= c<sub>i</sub><= d<sub>i</sub>< n` 内的 <strong>子字符串</strong> `s[c<sub>i</sub>:d<sub>i</sub>]` 中的字符重新排列。

对于每个查询，你的任务是判断执行操作后能否让 `s` 变成一个 <strong>回文串</strong> 。

每个查询与其他查询都是 <strong>独立的</strong> 。

请你返回一个下标从 <strong>0</strong> 开始的数组<em></em>`answer` ，如果第 `i` 个查询执行操作后，可以将 `s` 变为一个回文串，那么<em></em>`answer[i] = true`，否则为<em></em>`false` 。

- <strong>子字符串</strong> 指的是一个字符串中一段连续的字符序列。

- `s[x:y]` 表示 `s` 中从下标 `x` 到 `y` 且两个端点 <strong>都包含</strong> 的子字符串。

<strong>示例 1：</strong>

```
输入：s = "abcabc", queries = [[1,1,3,5],[0,2,5,5]]
输出：[true,true]
解释：这个例子中，有 2 个查询：
第一个查询：
- a0 = 1, b0 = 1, c0 = 3, d0 = 5
- 你可以重新排列 s[1:1] => abcabc 和 s[3:5] => abcabc 。
- 为了让 s 变为回文串，s[3:5] 可以重新排列得到 => abccba 。
- 现在 s 是一个回文串。所以 answer[0] = true 。
第二个查询：
- a1 = 0, b1 = 2, c1 = 5, d1 = 5.
- 你可以重新排列 s[0:2] => abcabc 和 s[5:5] => abcabc 。
- 为了让 s 变为回文串，s[0:2] 可以重新排列得到 => cbaabc 。
- 现在 s 是一个回文串，所以 answer[1] = true 。
```

<strong>示例 2：</strong>

```
输入：s = "abbcdecbba", queries = [[0,2,7,9]]
输出：[false]
解释：这个示例中，只有一个查询。
a0 = 0, b0 = 2, c0 = 7, d0 = 9.
你可以重新排列 s[0:2] => abbcdecbba 和 s[7:9] => abbcdecbba 。
无法通过重新排列这些子字符串使 s 变为一个回文串，因为 s[3:6] 不是一个回文串。
所以 answer[0] = false 。
```

<strong>示例 3：</strong>

```
输入：s = "acbcab", queries = [[1,2,4,5]]
输出：[true]
解释：这个示例中，只有一个查询。
a0 = 1, b0 = 2, c0 = 4, d0 = 5.
你可以重新排列 s[1:2] => acbcab 和 s[4:5] => acbcab 。
为了让 s 变为回文串，s[1:2] 可以重新排列得到 => abccab 。
然后 s[4:5] 重新排列得到 abccba 。
现在 s 是一个回文串，所以 answer[0] = true 。
```

<strong>提示：</strong>

- `2 <= n == s.length <= 10⁵`

- `1 <= queries.length <= 10⁵`

- `queries[i].length == 4`

- `a<sub>i</sub>== queries[i][0], b<sub>i</sub>== queries[i][1]`

- `c<sub>i</sub>== queries[i][2], d<sub>i</sub>== queries[i][3]`

- `0 <= a<sub>i</sub><= b<sub>i</sub>< n / 2`

- `n / 2 <= c<sub>i</sub><= d<sub>i</sub>< n`

- `n` 是一个偶数。

- `s` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**回文串重新排列查询**。它被标记为「数组、哈希表、字符串、前缀和」，难度为「困难」。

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
    def canMakePalindromeQueries(self, s: str, queries: list[list[int]]) -> list[bool]:
        n = len(s)
        m = n // 2
        rr = s[::-1]
        # R[i] = s[n-1-i], i in left coordinates
        # prefix counts of s and R over 0..m-1
        ps = [[0] * 26 for _ in range(m + 1)]
        pr = [[0] * 26 for _ in range(m + 1)]
        bad = [0] * (m + 1)
        for i in range(m):
            ps[i + 1] = ps[i][:]
            ps[i + 1][ord(s[i]) - 97] += 1
            pr[i + 1] = pr[i][:]
            pr[i + 1][ord(s[n - 1 - i]) - 97] += 1
            bad[i + 1] = bad[i] + (s[i] != s[n - 1 - i])

        def cr(pref, l, r):
            if l > r:
                return [0] * 26
            a = pref[r + 1]
            b = pref[l]
            return [a[i] - b[i] for i in range(26)]

        ans = []
        for a, b, c, d in queries:
            l1, r1 = a, b
            l2, r2 = n - 1 - d, n - 1 - c
            # global anagram halves
            tot1 = cr(ps, 0, m - 1)
            tot2 = cr(pr, 0, m - 1)
            if tot1 != tot2:
                ans.append(False)
                continue
            # mismatches outside union
            interL, interR = max(l1, l2), min(r1, r2)
            badA = bad[r1 + 1] - bad[l1]
            if interL <= interR:
                badUnion = badA + (bad[r2 + 1] - bad[interR + 1]) + (bad[interL] - bad[l2])
            else:
                badUnion = badA + bad[r2 + 1] - bad[l2]
            if bad[m] - badUnion != 0:
                ans.append(False)
                continue
            # left A must cover fixed right on A\B
            ca = cr(ps, l1, r1)
            if interL <= interR:
                req = cr(pr, l1, interL - 1)
                for i in range(26):
                    req[i] += cr(pr, interR + 1, r1)[i]
            else:
                req = cr(pr, l1, r1)
            if any(ca[i] < req[i] for i in range(26)):
                ans.append(False)
                continue
            # right B must cover fixed left on B\A
            cb = cr(pr, l2, r2)
            if interL <= interR:
                req2 = cr(ps, l2, interL - 1)
                extra = cr(ps, interR + 1, r2)
                for i in range(26):
                    req2[i] += extra[i]
            else:
                req2 = cr(ps, l2, r2)
            if any(cb[i] < req2[i] for i in range(26)):
                ans.append(False)
                continue
            ans.append(True)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 9 处循环；首个循环在第 8 行：`ps = [[0] * 26 for _ in range(m + 1)]` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return [0] * 26`；第 23 行 `return [a[i] - b[i] for i in range(26)]` |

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
    A["读题：回文串重新排列查询"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

