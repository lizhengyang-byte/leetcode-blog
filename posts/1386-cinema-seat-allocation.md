---
title: "1386. 安排电影院座位"
problem_id: "1386"
slug: "cinema-seat-allocation"
difficulty: "中等"
category: "哈希表"
tags: ["贪心", "位运算", "数组", "哈希表"]
language: "Python 3"
source: "https://leetcode.cn/problems/cinema-seat-allocation/"
generated: "2026-12-05"
---

# 1386. 安排电影院座位

> **难度**：中等　**主题**：贪心 · 位运算 · 数组 · 哈希表　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/cinema-seat-allocation/)

## 一、题意与约束

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/03/21/cinema_seats_1.png)

如上图所示，电影院的观影厅中有 `n` 行座位，行编号从 1 到 `n` ，且每一行内总共有 10 个座位，列编号从 1 到 10 。

给定一个二维数组 `reservedSeats` ，其中 `reservedSeats[i] = [row<sub>i</sub>, seat<sub>i</sub>]` 表示第 `row<sub>i</sub>` 行的座位 `seat<sub>i</sub>` 已经被预定。

四人小组必须被安排在同一排的四个座位上。该小组可以坐在以下座位块之一：

- 座位 `2, 3, 4, 5`

- 座位 `4, 5, 6, 7`

- 座位 `6, 7, 8, 9`

只有当该块中的所有座位都 <strong>没有</strong> 被预订时，才能使用该块。每个座位 <strong>最多</strong> 只能分配给一个小组。

返回一个整数，表示可以分配的 <strong>最大</strong> 四人小组数量。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/03/21/cinema_seats_3.png)

```
输入：n = 3, reservedSeats = [[1,2],[1,3],[1,8],[2,6],[3,1],[3,10]]
输出：4
解释：上图所示是最优的安排方案，总共可以安排 4 个家庭。蓝色的叉表示被预约的座位，橙色的连续座位表示一个 4 人家庭。
```

<strong>示例 2：</strong>

```
输入：n = 2, reservedSeats = [[2,1],[1,8],[2,6]]
输出：2
```

<strong>示例 3：</strong>

```
输入：n = 4, reservedSeats = [[4,3],[1,4],[4,6],[1,7]]
输出：4
```

<strong>提示：</strong>

- `1 <= n <= 10⁹`

- `1 <= reservedSeats.length <= min(10 * n, 10⁴)`

- `reservedSeats[i] == [row<sub>i</sub>, seat<sub>i</sub>]`

- `1 <= row<sub>i</sub><= n`

- `1 <= seat<sub>i</sub><= 10`

- 所有 `reservedSeats[i]` 都是互不相同的。

## 二、思考过程

先抓住题目的对象与目标：**安排电影院座位**。它被标记为「贪心、位运算、数组、哈希表」，难度为「中等」。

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
    def maxNumberOfFamilies(self, n, reservedSeats):
        from collections import defaultdict
        rows = defaultdict(set)
        for r, c in reservedSeats:
            rows[r].add(c)
        res = (n - len(rows)) * 2
        for seats in rows.values():
            left = not (2 in seats or 3 in seats or 4 in seats or 5 in seats)
            mid = not (4 in seats or 5 in seats or 6 in seats or 7 in seats)
            right = not (6 in seats or 7 in seats or 8 in seats or 9 in seats)
            if left and right:
                res += 2
            elif left or mid or right:
                res += 1
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for r, c in reservedSeats:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 16 行 `return res` |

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
    A["读题：安排电影院座位"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

