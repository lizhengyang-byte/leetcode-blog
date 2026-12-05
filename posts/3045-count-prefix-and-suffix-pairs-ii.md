---
title: "3045. 统计前后缀下标对 II"
problem_id: "3045"
slug: "count-prefix-and-suffix-pairs-ii"
difficulty: "困难"
category: "哈希表"
tags: ["字典树", "数组", "字符串", "String Matching", "哈希函数", "滚动哈希", "扩展 KMP"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-prefix-and-suffix-pairs-ii/"
generated: "2026-12-05"
---

# 3045. 统计前后缀下标对 II

> **难度**：困难　**主题**：字典树 · 数组 · 字符串 · String Matching · 哈希函数 · 滚动哈希 · 扩展 KMP　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-prefix-and-suffix-pairs-ii/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的字符串数组 `words` 。

定义一个 <strong>布尔</strong>函数 `isPrefixAndSuffix` ，它接受两个字符串参数 `str1` 和 `str2` ：

- 当 `str1` 同时是 `str2` 的前缀（prefix）和后缀（suffix）时，`isPrefixAndSuffix(str1, str2)` 返回 `true`，否则返回 `false`。

例如，`isPrefixAndSuffix("aba", "ababa")` 返回 `true`，因为 `"aba"` 既是 `"ababa"` 的前缀，也是 `"ababa"` 的后缀，但是 `isPrefixAndSuffix("abc", "abcd")` 返回`false`。

以整数形式，返回满足 `i < j` 且 `isPrefixAndSuffix(words[i], words[j])` 为 `true` 的下标对 `(i, j)` 的<strong>数量</strong>。

<strong>示例 1：</strong>

```
输入：words = ["a","aba","ababa","aa"]
输出：4
解释：在本示例中，计数的下标对包括：
i = 0 且 j = 1 ，因为 isPrefixAndSuffix("a", "aba") 为 true 。
i = 0 且 j = 2 ，因为 isPrefixAndSuffix("a", "ababa") 为 true 。
i = 0 且 j = 3 ，因为 isPrefixAndSuffix("a", "aa") 为 true 。
i = 1 且 j = 2 ，因为 isPrefixAndSuffix("aba", "ababa") 为 true 。
因此，答案是 4 。
```

<strong>示例 2：</strong>

```
输入：words = ["pa","papa","ma","mama"]
输出：2
解释：在本示例中，计数的下标对包括：
i = 0 且 j = 1 ，因为 isPrefixAndSuffix("pa", "papa") 为 true 。
i = 2 且 j = 3 ，因为 isPrefixAndSuffix("ma", "mama") 为 true 。
因此，答案是 2 。
```

<strong>示例 3：</strong>

```
输入：words = ["abab","ab"]
输出：0
解释：在本示例中，唯一有效的下标对是 i = 0 且 j = 1 ，但是 isPrefixAndSuffix("abab", "ab") 为 false 。
因此，答案是 0 。
```

<strong>提示：</strong>

- `1 <= words.length <= 10⁵`

- `1 <= words[i].length <= 10⁵`

- `words[i]` 仅由小写英文字母组成。

- 所有 `words[i]` 的长度之和不超过 `5 * 10⁵` 。

## 二、思考过程

先抓住题目的对象与目标：**统计前后缀下标对 II**。它被标记为「字典树、数组、字符串、String Matching」，难度为「困难」。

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
    def countPrefixSuffixPairs(self, words: List[str]) -> int:
        MOD = 10 ** 9 + 7
        B = 131
        child = {}
        pf = [0]
        rs = [0]
        cnt = [0]
        total = 0
        for w in words:
            n = len(w)
            # prefix hashes (standard) and suffix hashes (reversed convention)
            ph = [0] * (n + 1)
            sh = [0] * (n + 1)
            p = 1
            for L in range(1, n + 1):
                ph[L] = (ph[L - 1] * B + (ord(w[L - 1]) - 96)) % MOD
                c = ord(w[n - L]) - 96
                sh[L] = (sh[L - 1] + c * p) % MOD
                p = p * B % MOD
            node = 0
            L = 0
            for i in range(n - 1, -1, -1):
                c = ord(w[i]) - 96
                nnode = child.get((node, c))
                if nnode is None:
                    break
                node = nnode
                L += 1
                if cnt[node] and pf[node] == ph[L] and rs[node] == sh[L]:
                    total += cnt[node]
            node = 0
            fwd = 0
            rev = 0
            q = 1
            for i in range(n - 1, -1, -1):
                c = ord(w[i]) - 96
                key = (node, c)
                nnode = child.get(key)
                if nnode is None:
                    nnode = len(pf)
                    child[key] = nnode
                    pf.append(0)
                    rs.append(0)
                    cnt.append(0)
                node = nnode
                rev = (rev + c * q) % MOD
                q = q * B % MOD
            fwd = ph[n]
            pf[node] = fwd
            rs[node] = rev
            cnt[node] += 1
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 11 行：`for w in words:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 54 行 `return total` |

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
    A["读题：统计前后缀下标对 II"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

