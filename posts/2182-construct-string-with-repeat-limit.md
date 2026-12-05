---
title: "2182. 构造限制重复的字符串"
problem_id: "2182"
slug: "construct-string-with-repeat-limit"
difficulty: "中等"
category: "哈希表"
tags: ["贪心", "哈希表", "字符串", "计数", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/construct-string-with-repeat-limit/"
generated: "2026-12-05"
---

# 2182. 构造限制重复的字符串

> **难度**：中等　**主题**：贪心 · 哈希表 · 字符串 · 计数 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/construct-string-with-repeat-limit/)

## 一、题意与约束

给你一个字符串 `s` 和一个整数 `repeatLimit` ，用 `s` 中的字符构造一个新字符串 `repeatLimitedString` ，使任何字母 <strong>连续</strong> 出现的次数都不超过 `repeatLimit` 次。你不必使用 `s` 中的全部字符。

返回 <strong>字典序最大的</strong><em></em>`repeatLimitedString` 。

如果在字符串 `a` 和 `b` 不同的第一个位置，字符串 `a` 中的字母在字母表中出现时间比字符串 `b` 对应的字母晚，则认为字符串 `a` 比字符串 `b` <strong>字典序更大</strong> 。如果字符串中前 `min(a.length, b.length)` 个字符都相同，那么较长的字符串字典序更大。

<strong>示例 1：</strong>

```
输入：s = "cczazcc", repeatLimit = 3
输出："zzcccac"
解释：使用 s 中的所有字符来构造 repeatLimitedString "zzcccac"。
字母 'a' 连续出现至多 1 次。
字母 'c' 连续出现至多 3 次。
字母 'z' 连续出现至多 2 次。
因此，没有字母连续出现超过 repeatLimit 次，字符串是一个有效的 repeatLimitedString 。
该字符串是字典序最大的 repeatLimitedString ，所以返回 "zzcccac" 。
注意，尽管 "zzcccca" 字典序更大，但字母 'c' 连续出现超过 3 次，所以它不是一个有效的 repeatLimitedString 。
```

<strong>示例 2：</strong>

```
输入：s = "aababab", repeatLimit = 2
输出："bbabaa"
解释：
使用 s 中的一些字符来构造 repeatLimitedString "bbabaa"。 
字母 'a' 连续出现至多 2 次。 
字母 'b' 连续出现至多 2 次。 
因此，没有字母连续出现超过 repeatLimit 次，字符串是一个有效的 repeatLimitedString 。 
该字符串是字典序最大的 repeatLimitedString ，所以返回 "bbabaa" 。 
注意，尽管 "bbabaaa" 字典序更大，但字母 'a' 连续出现超过 2 次，所以它不是一个有效的 repeatLimitedString 。
```

<strong>提示：</strong>

- `1 <= repeatLimit <= s.length <= 10⁵`

- `s` 由小写英文字母组成

## 二、思考过程

先抓住题目的对象与目标：**构造限制重复的字符串**。它被标记为「贪心、哈希表、字符串、计数」，难度为「中等」。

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
from collections import Counter
import heapq

class Solution:
    def repeatLimitedString(self, s, repeatLimit):
        cnt = Counter(s)
        heap = [(-ord(c), v) for c, v in cnt.items()]
        heapq.heapify(heap)
        res = []
        while heap:
            neg, v = heapq.heappop(heap)
            ch = chr(-neg)
            take = min(v, repeatLimit)
            res.append(ch * take)
            v -= take
            if v > 0:
                if not heap:
                    break
                neg2, v2 = heapq.heappop(heap)
                res.append(chr(-neg2))
                v2 -= 1
                if v2 > 0:
                    heapq.heappush(heap, (neg2, v2))
                heapq.heappush(heap, (neg, v))
        return ''.join(res)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 4 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 7 行：`heap = [(-ord(c), v) for c, v in cnt.items()]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 25 行 `return ''.join(res)` |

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
    A["读题：构造限制重复的字符串"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

