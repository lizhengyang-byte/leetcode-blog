---
title: "1733. 需要教语言的最少人数"
problem_id: "1733"
slug: "minimum-number-of-people-to-teach"
difficulty: "中等"
category: "哈希表"
tags: ["贪心", "数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-number-of-people-to-teach/"
generated: "2026-12-05"
---

# 1733. 需要教语言的最少人数

> **难度**：中等　**主题**：贪心 · 数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-number-of-people-to-teach/)

## 一、题意与约束

在一个由 `m` 个用户组成的社交网络里，我们获取到一些用户之间的好友关系。两个用户之间可以相互沟通的条件是他们都掌握同一门语言。

给你一个整数 `n` ，数组 `languages` 和数组 `friendships` ，它们的含义如下：

- 总共有 `n` 种语言，编号从 `1` 到 `n` 。

- `languages[i]` 是第 `i` 位用户掌握的语言集合。

- `friendships[i] = [u<sub>​​​​​​i</sub>​​​, v<sub>​​​​​​i</sub>]` 表示 `u<sup>​​​​​</sup><sub>​​​​​​i</sub>`​​​​​ 和 `v<sub>i</sub>` 为好友关系。

你可以选择 <strong>一门</strong> 语言并教会一些用户，使得所有好友之间都可以相互沟通。请返回你 <strong>最少</strong> 需要教会多少名用户。

请注意，好友关系没有传递性，也就是说如果 `x` 和 `y` 是好友，且 `y` 和 `z` 是好友， `x` 和 `z` 不一定是好友。

<strong>示例 1：</strong>

```
输入：n = 2, languages = [[1],[2],[1,2]], friendships = [[1,2],[1,3],[2,3]]
输出：1
解释：你可以选择教用户 1 第二门语言，也可以选择教用户 2 第一门语言。
```

<strong>示例 2：</strong>

```
输入：n = 3, languages = [[2],[1,3],[1,2],[3]], friendships = [[1,4],[1,2],[3,4],[2,3]]
输出：2
解释：教用户 1 和用户 3 第三门语言，需要教 2 名用户。
```

<strong>提示：</strong>

- `2 <= n <= 500`

- `languages.length == m`

- `1 <= m <= 500`

- `1 <= languages[i].length <= n`

- `1 <= languages[i][j] <= n`

- `1 <= u<sub>​​​​​​i</sub>< v<sub>​​​​​​i</sub><= languages.length`

- `1 <= friendships.length <= 500`

- 所有的好友关系 `(u<sub>​​​​​i,</sub>v<sub>​​​​​​i</sub>)` 都是唯一的。

- `languages[i]` 中包含的值互不相同。

## 二、思考过程

先抓住题目的对象与目标：**需要教语言的最少人数**。它被标记为「贪心、数组、哈希表」，难度为「中等」。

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
    def minimumTeachings(self, n, languages, friendships):
        from collections import Counter
        lang_sets = [set(x) for x in languages]
        need = set()
        for u, v in friendships:
            a, b = u - 1, v - 1
            if not (lang_sets[a] & lang_sets[b]):
                need.add(a)
                need.add(b)
        if not need:
            return 0
        cnt = Counter()
        for u in need:
            for l in lang_sets[u]:
                cnt[l] += 1
        best = max(cnt.values()) if cnt else 0
        return len(need) - best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 4 行：`lang_sets = [set(x) for x in languages]` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 12 行 `return 0`；第 18 行 `return len(need) - best` |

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
    A["读题：需要教语言的最少人数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

