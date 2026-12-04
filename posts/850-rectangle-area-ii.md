---
title: "850. 矩形面积 II"
problem_id: "850"
slug: "rectangle-area-ii"
difficulty: "困难"
category: "树与递归"
tags: ["线段树", "数组", "有序集合", "扫描线"]
language: "Python 3"
source: "https://leetcode.cn/problems/rectangle-area-ii/"
generated: "2026-12-04"
---

# 850. 矩形面积 II

> **难度**：困难　**主题**：线段树 · 数组 · 有序集合 · 扫描线　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/rectangle-area-ii/)

## 一、题意与约束

给你一个轴对齐的二维数组 `rectangles` 。 对于 `rectangle[i] = [x1, y1, x2, y2]`，其中 `(x<sub>i1</sub>, y<sub>i1</sub>)` 是该矩形 <strong>左下角</strong> 的坐标， `(x<sub>i2</sub>, y<sub>i2</sub>)` 是该矩形 <strong>右上角</strong> 的坐标。

计算平面中所有 `rectangles` 所覆盖的 <strong>总面积</strong>。任何被两个或多个矩形覆盖的区域应只计算 <strong>一次</strong> 。

返回<em><strong>总面积</strong></em>。因为答案可能太大，返回 `10⁹+ 7` 的 <strong>模</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://s3-lc-upload.s3.amazonaws.com/uploads/2018/06/06/rectangle_area_ii_pic.png)

```
输入：rectangles = [[0,0,2,2],[1,0,2,3],[1,0,3,1]]
输出：6
解释：如图所示，三个矩形覆盖了总面积为 6 的区域。
从(1,1)到(2,2)，绿色矩形和红色矩形重叠。
从(1,0)到(2,3)，三个矩形都重叠。
```

<strong>示例 2：</strong>

```
输入：rectangles = [[0,0,1000000000,1000000000]]
输出：49
解释：答案是 1018 对 (109 + 7) 取模的结果， 即 49 。
```

<strong>提示：</strong>

- `1 <= rectangles.length <= 200`

- `rectanges[i].length = 4`

- `0 <= x<sub>i1</sub>, y<sub>i1</sub>, x<sub>i2</sub>, y<sub>i2</sub><= 10⁹`

- `x<sub>i1</sub><= x<sub>i2</sub>`

- `y<sub>i1</sub><= y<sub>i2</sub>`

- 所有矩阵面积不为 0。

## 二、思考过程

先抓住题目的对象与目标：**矩形面积 II**。它被标记为「线段树、数组、有序集合、扫描线」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3
class Solution:
    def rectangleArea(self, rectangles):
        MOD = 10 ** 9 + 7
        xs = sorted({x for r in rectangles for x in (r[0], r[2])})
        total = 0
        for i in range(len(xs) - 1):
            xl, xr = xs[i], xs[i + 1]
            ev = []
            for x1, y1, x2, y2 in rectangles:
                if x1 < xr and x2 > xl:
                    ev.append((y1, 1))
                    ev.append((y2, -1))
            ev.sort(key=lambda t: (t[0], -t[1]))
            cnt = 0; prev = None; ylen = 0
            for y, d in ev:
                if cnt > 0 and prev is not None:
                    ylen += y - prev
                cnt += d
                prev = y
            total = (total + (xr - xl) * ylen) % MOD
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 4 行：`xs = sorted({x for r in rectangles for x in (r[0], r[2])})` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 21 行 `return total` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：矩形面积 II"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

