---
title: "1654. 到家的最少跳跃次数"
problem_id: "1654"
slug: "minimum-jumps-to-reach-home"
difficulty: "中等"
category: "哈希表"
tags: ["广度优先搜索", "数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-jumps-to-reach-home/"
generated: "2026-12-05"
---

# 1654. 到家的最少跳跃次数

> **难度**：中等　**主题**：广度优先搜索 · 数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-jumps-to-reach-home/)

## 一、题意与约束

有一只跳蚤的家在数轴上的位置 `x` 处。请你帮助它从位置 `0` 出发，到达它的家。

跳蚤跳跃的规则如下：

- 它可以 <strong>往前</strong> 跳恰好 `a` 个位置（即往右跳）。

- 它可以 <strong>往后</strong> 跳恰好 `b` 个位置（即往左跳）。

- 它不能 <strong>连续</strong> 往后跳 `2` 次。

- 它不能跳到任何 `forbidden` 数组中的位置。

跳蚤可以往前跳 <strong>超过</strong> 它的家的位置，但是它 <strong>不能跳到负整数</strong> 的位置。

给你一个整数数组 `forbidden` ，其中 `forbidden[i]` 是跳蚤不能跳到的位置，同时给你整数 `a`， `b` 和 `x` ，请你返回跳蚤到家的最少跳跃次数。如果没有恰好到达 `x` 的可行方案，请你返回 `-1` 。

<strong>示例 1：</strong>

```
输入：forbidden = [14,4,18,1,15], a = 3, b = 15, x = 9
输出：3
解释：往前跳 3 次（0 -> 3 -> 6 -> 9），跳蚤就到家了。
```

<strong>示例 2：</strong>

```
输入：forbidden = [8,3,16,6,12,20], a = 15, b = 13, x = 11
输出：-1
```

<strong>示例 3：</strong>

```
输入：forbidden = [1,6,2,14,5,17,4], a = 16, b = 9, x = 7
输出：2
解释：往前跳一次（0 -> 16），然后往回跳一次（16 -> 7），跳蚤就到家了。
```

<strong>提示：</strong>

- `1 <= forbidden.length <= 1000`

- `1 <= a, b, forbidden[i] <= 2000`

- `0 <= x <= 2000`

- `forbidden` 中所有位置互不相同。

- 位置 `x` 不在 `forbidden` 中。

## 二、思考过程

先抓住题目的对象与目标：**到家的最少跳跃次数**。它被标记为「广度优先搜索、数组、哈希表」，难度为「中等」。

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
    def minimumJumps(self, forbidden, a, b, x):
        from collections import deque
        forbid = set(forbidden)
        limit = max(x, max(forbidden) if forbidden else 0) + a + b
        q = deque([(0, 0, 0)])
        seen = {(0, 0)}
        while q:
            pos, back, steps = q.popleft()
            if pos == x:
                return steps
            for nxt, nb in ((pos + a, 0), (pos - b, 1)):
                if nxt < 0 or nxt > limit or nxt in forbid or (nb and back):
                    continue
                if (nxt, nb) not in seen:
                    seen.add((nxt, nb))
                    q.append((nxt, nb, steps + 1))
        return -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 8 行：`while q:` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引；队列控制搜索顺序 |
| 返回 | 第 11 行 `return steps`；第 18 行 `return -1` |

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
    A["读题：到家的最少跳跃次数"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

