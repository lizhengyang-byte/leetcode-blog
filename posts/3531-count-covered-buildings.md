---
title: "3531. 统计被覆盖的建筑"
problem_id: "3531"
slug: "count-covered-buildings"
difficulty: "中等"
category: "哈希表"
tags: ["数组", "哈希表", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/count-covered-buildings/"
generated: "2026-12-05"
---

# 3531. 统计被覆盖的建筑

> **难度**：中等　**主题**：数组 · 哈希表 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/count-covered-buildings/)

## 一、题意与约束

给你一个正整数 `n`，表示一个 `n x n` 的城市，同时给定一个二维数组 `buildings`，其中 `buildings[i] = [x, y]` 表示位于坐标 `[x, y]` 的一个 <strong>唯一</strong>建筑。

如果一个建筑在四个方向（左、右、上、下）中每个方向上都至少存在一个建筑，则称该建筑 <strong>被覆盖</strong>。

返回 <strong>被覆盖</strong>的建筑数量。

<strong>示例 1：</strong>

![题面示意图](https://pic.leetcode.cn/1745660407-qtNUjI-telegram-cloud-photo-size-5-6212982906394101085-m.jpg)

<strong>输入:</strong> n = 3, buildings = [[1,2],[2,2],[3,2],[2,1],[2,3]]

<strong>输出:</strong> 1

<strong>解释:</strong>

- 只有建筑 `[2,2]` 被覆盖，因为它在每个方向上都至少存在一个建筑：

- 上方 (`[1,2]`)

- 下方 (`[3,2]`)

- 左方 (`[2,1]`)

- 右方 (`[2,3]`)

- 因此，被覆盖的建筑数量是 1。

<strong>示例 2：</strong>

![题面示意图](https://pic.leetcode.cn/1745660407-tUMUKl-telegram-cloud-photo-size-5-6212982906394101086-m.jpg)

<strong>输入:</strong> n = 3, buildings = [[1,1],[1,2],[2,1],[2,2]]

<strong>输出:</strong> 0

<strong>解释:</strong>

- 没有任何一个建筑在每个方向上都有至少一个建筑。

<strong>示例 3：</strong>

![题面示意图](https://pic.leetcode.cn/1745660407-bQIwBX-telegram-cloud-photo-size-5-6248862251436067566-x.jpg)

<strong>输入:</strong> n = 5, buildings = [[1,3],[3,2],[3,3],[3,5],[5,3]]

<strong>输出:</strong> 1

<strong>解释:</strong>

- 只有建筑 `[3,3]` 被覆盖，因为它在每个方向上至少存在一个建筑：

- 上方 (`[1,3]`)

- 下方 (`[5,3]`)

- 左方 (`[3,2]`)

- 右方 (`[3,5]`)

- 因此，被覆盖的建筑数量是 1。

<strong>提示：</strong>

- `2 <= n <= 10⁵`

- `1 <= buildings.length <= 10⁵`

- `buildings[i] = [x, y]`

- `1 <= x, y <= n`

- `buildings` 中所有坐标均 <strong>唯一</strong>。

## 二、思考过程

先抓住题目的对象与目标：**统计被覆盖的建筑**。它被标记为「数组、哈希表、排序」，难度为「中等」。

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
    def countCoveredBuildings(self, n: int, buildings: List[List[int]]) -> int:
        rx = {}
        ry = {}
        for x, y in buildings:
            if x not in rx:
                rx[x] = [y, y]
            else:
                rx[x] = [min(rx[x][0], y), max(rx[x][1], y)]
            if y not in ry:
                ry[y] = [x, x]
            else:
                ry[y] = [min(ry[y][0], x), max(ry[y][1], x)]
        cnt = 0
        for x, y in buildings:
            if rx[x][0] < y < rx[x][1] and ry[y][0] < x < ry[y][1]:
                cnt += 1
        return cnt

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for x, y in buildings:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 18 行 `return cnt` |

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
    A["读题：统计被覆盖的建筑"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

