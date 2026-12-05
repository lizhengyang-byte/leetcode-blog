---
title: "3025. 人员站位的方案数 I"
problem_id: "3025"
slug: "find-the-number-of-ways-to-place-people-i"
difficulty: "中等"
category: "回溯与搜索"
tags: ["几何", "数组", "数学", "枚举", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-the-number-of-ways-to-place-people-i/"
generated: "2026-12-05"
---

# 3025. 人员站位的方案数 I

> **难度**：中等　**主题**：几何 · 数组 · 数学 · 枚举 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-the-number-of-ways-to-place-people-i/)

## 一、题意与约束

给你一个 `n x 2` 的二维数组 `points` ，它表示二维平面上的一些点坐标，其中 `points[i] = [x<sub>i</sub>, y<sub>i</sub>]` 。

计算点对 `(A, B)` 的数量，其中

- `A` 在 `B` 的左上角，并且

- 它们形成的长方形中（或直线上）没有其它点（<strong>包括边界</strong>），除了点 `A` 和点 `B`。

返回数量。

<strong>示例 1：</strong>

<strong>输入：</strong>points = [[1,1],[2,2],[3,3]]

<strong>输出：</strong>0

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/01/04/example1alicebob.png)

没有办法选择 `A` 和 `B`，使得 `A` 在 `B` 的左上角。

<strong>示例 2：</strong>

<strong>输入：</strong>points = [[6,2],[4,4],[2,6]]

<strong>输出：</strong>2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/25/t2.jpg)

- 左边的是点对 `(points[1], points[0])`，其中 `points[1]` 在 `points[0]` 的左上角，并且形成的长方形内部是空的。

- 中间的是点对 `(points[2], points[1])`，和左边的一样是合法的点对。

- 右边的是点对 `(points[2], points[0])`，其中 `points[2]` 在 `points[0]` 的左上角，但 `points[1]` 在长方形内部，所以不是一个合法的点对。

<strong>示例 3：</strong>

<strong>输入：</strong>points = [[3,1],[1,3],[1,1]]

<strong>输出：</strong>2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/25/t3.jpg)

- 左边的是点对 `(points[2], points[0])`，其中 `points[2]` 在 `points[0]` 的左上角并且在它们形成的直线上没有其它点。注意两个点形成一条线的情况是合法的。

- 中间的是点对 `(points[1], points[2])`，和左边一样也是合法的点对。

- 右边的是点对 `(points[1], points[0])`，它不是合法的点对，因为 `points[2]` 在长方形的边上。

<strong>提示：</strong>

- `2 <= n <= 50`

- `points[i].length == 2`

- `0 <= points[i][0], points[i][1] <= 50`

- `points[i]` 点对两两不同。

## 二、思考过程

先抓住题目的对象与目标：**人员站位的方案数 I**。它被标记为「几何、数组、数学、枚举」，难度为「中等」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
class Solution:
    def numberOfPairs(self, points: List[List[int]]) -> int:
        n = len(points)
        ans = 0
        for ai, (x1, y1) in enumerate(points):
            for bi, (x2, y2) in enumerate(points):
                if x2 < x1 or y2 > y1:
                    continue
                if x1 == x2 and y1 == y2:
                    continue
                ok = True
                for k, (x, y) in enumerate(points):
                    if k == ai or k == bi:
                        continue
                    if x1 <= x <= x2 and y2 <= y <= y1:
                        ok = False
                        break
                if ok:
                    ans += 1
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for ai, (x1, y1) in enumerate(points):` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 20 行 `return ans` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：人员站位的方案数 I"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

