---
title: "963. 最小面积矩形 II"
problem_id: "963"
slug: "minimum-area-rectangle-ii"
difficulty: "中等"
category: "哈希表"
tags: ["几何", "数组", "哈希表", "数学"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-area-rectangle-ii/"
generated: "2026-12-05"
---

# 963. 最小面积矩形 II

> **难度**：中等　**主题**：几何 · 数组 · 哈希表 · 数学　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-area-rectangle-ii/)

## 一、题意与约束

给你一个 <strong>X-Y</strong>平面上的点数组 `points`，其中 `points[i] = [x<sub>i</sub>, y<sub>i</sub>]`。

返回由这些点形成的任意矩形的最小面积，矩形的边 <strong>不一定</strong>平行于 X 轴和 Y 轴。如果不存在这样的矩形，则返回 `0`。

答案只需在`10⁻⁵` 的误差范围内即可被视作正确答案。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2018/12/21/1a.png)

```
输入： points = [[1,2],[2,1],[1,0],[0,1]]
输出： 2.00000
解释： 最小面积矩形由 [1,2]、[2,1]、[1,0]、[0,1] 组成，其面积为 2。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2018/12/22/2.png)

```
输入： points = [[0,1],[2,1],[1,1],[1,0],[2,0]]
输出： 1.00000
解释： 最小面积矩形由 [1,0]、[1,1]、[2,1]、[2,0] 组成，其面积为 1。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2018/12/22/3.png)

```
输入： points = [[0,3],[1,2],[3,1],[1,3],[2,1]]
输出： 0
解释： 无法由这些点组成任何矩形。
```

<strong>提示：</strong>

- `1 <= points.length <= 50`

- `points[i].length == 2`

- `0 <= x<sub>i</sub>, y<sub>i</sub><= 4 * 10⁴`

- 所有给定的点都是 <strong>唯一</strong>的。

## 二、思考过程

先抓住题目的对象与目标：**最小面积矩形 II**。它被标记为「几何、数组、哈希表、数学」，难度为「中等」。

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
    def minAreaFreeRect(self, points):
        pts = [tuple(p) for p in points]
        S = set(pts)
        n = len(pts)
        best = float('inf')
        for k in range(n):
            xk, yk = pts[k]
            for i in range(n):
                if i == k:
                    continue
                xi, yi = pts[i]
                for j in range(i + 1, n):
                    if j == k:
                        continue
                    xj, yj = pts[j]
                    v1 = (xi - xk, yi - yk)
                    v2 = (xj - xk, yj - yk)
                    if v1[0] * v2[0] + v1[1] * v2[1] != 0:
                        continue
                    x4 = xi + xj - xk; y4 = yi + yj - yk
                    if (x4, y4) in S:
                        area = abs(v1[0] * v2[1] - v1[1] * v2[0])
                        if area > 0:
                            best = min(best, area)
        return 0 if best == float('inf') else best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 3 行：`pts = [tuple(p) for p in points]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 26 行 `return 0 if best == float('inf') else best` |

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
    A["读题：最小面积矩形 II"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

