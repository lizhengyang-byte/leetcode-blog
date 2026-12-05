---
title: "1942. 最小未被占据椅子的编号"
problem_id: "1942"
slug: "the-number-of-the-smallest-unoccupied-chair"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "堆"]
language: "Python 3"
source: "https://leetcode.cn/problems/the-number-of-the-smallest-unoccupied-chair/"
generated: "2026-12-05"
---

# 1942. 最小未被占据椅子的编号

> **难度**：中等　**主题**：数组 · 哈希表 · 堆　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/the-number-of-the-smallest-unoccupied-chair/)

## 一、题意与约束

有 `n` 个朋友在举办一个派对，这些朋友从 `0` 到 `n - 1` 编号。派对里有 <strong>无数</strong> 张椅子，编号为 `0` 到 `infinity` 。当一个朋友到达派对时，他会占据 <strong>编号最小</strong> 且未被占据的椅子。

- 比方说，当一个朋友到达时，如果椅子 `0` ，`1` 和 `5` 被占据了，那么他会占据 `2` 号椅子。

当一个朋友离开派对时，他的椅子会立刻变成未占据状态。如果同一时刻有另一个朋友到达，可以立即占据这张椅子。

给你一个下标从 <strong>0</strong> 开始的二维整数数组 `times` ，其中 `times[i] = [arrival<sub>i</sub>, leaving<sub>i</sub>]` 表示第 `i` 个朋友到达和离开的时刻，同时给你一个整数 `targetFriend` 。所有到达时间 <strong>互不相同</strong> 。

请你返回编号为 `targetFriend` 的朋友占据的 <strong>椅子编号</strong> 。

<strong>示例 1：</strong>

```
输入：times = [[1,4],[2,3],[4,6]], targetFriend = 1
输出：1
解释：
- 朋友 0 时刻 1 到达，占据椅子 0 。
- 朋友 1 时刻 2 到达，占据椅子 1 。
- 朋友 1 时刻 3 离开，椅子 1 变成未占据。
- 朋友 0 时刻 4 离开，椅子 0 变成未占据。
- 朋友 2 时刻 4 到达，占据椅子 0 。
朋友 1 占据椅子 1 ，所以返回 1 。
```

<strong>示例 2：</strong>

```
输入：times = [[3,10],[1,5],[2,6]], targetFriend = 0
输出：2
解释：
- 朋友 1 时刻 1 到达，占据椅子 0 。
- 朋友 2 时刻 2 到达，占据椅子 1 。
- 朋友 0 时刻 3 到达，占据椅子 2 。
- 朋友 1 时刻 5 离开，椅子 0 变成未占据。
- 朋友 2 时刻 6 离开，椅子 1 变成未占据。
- 朋友 0 时刻 10 离开，椅子 2 变成未占据。
朋友 0 占据椅子 2 ，所以返回 2 。
```

<strong>提示：</strong>

- `n == times.length`

- `2 <= n <= 10⁴`

- `times[i].length == 2`

- `1 <= arrival<sub>i</sub>< leaving<sub>i</sub><= 10⁵`

- `0 <= targetFriend <= n - 1`

- 每个 `arrival<sub>i</sub>` 时刻 <strong>互不相同</strong> 。

## 二、思考过程

先抓住题目的对象与目标：**最小未被占据椅子的编号**。它被标记为「数组、哈希表、堆」，难度为「中等」。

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
import heapq
class Solution:
    def smallestChair(self, times, targetFriend):
        n=len(times); order=sorted(range(n),key=lambda i:times[i][0])
        free=list(range(n)); heapq.heapify(free); busy=[]; seat=[0]*n
        for idx in order:
            a,l=times[idx]
            while busy and busy[0][0]<=a:
                _,s=heapq.heappop(busy); heapq.heappush(free,s)
            s=heapq.heappop(free)
            seat[idx]=s
            heapq.heappush(busy,(l,s))
            if idx==targetFriend: return s
        return -1
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`for idx in order:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 堆维护候选顺序 |
| 返回 | 第 13 行 `if idx==targetFriend: return s`；第 14 行 `return -1` |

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
    A["读题：最小未被占据椅子的编号"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

