---
title: "391. 完美矩形"
problem_id: "391"
slug: "perfect-rectangle"
difficulty: "困难"
category: "哈希表"
tags: ["几何", "数组", "哈希表", "数学", "扫描线"]
language: "Python 3"
source: "https://leetcode.cn/problems/perfect-rectangle/"
generated: "2026-12-05"
---

# 391. 完美矩形

> **难度**：困难　**主题**：几何 · 数组 · 哈希表 · 数学 · 扫描线　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/perfect-rectangle/)

## 一、题意与约束

给你一个数组 `rectangles` ，其中 `rectangles[i] = [x<sub>i</sub>, y<sub>i</sub>, a<sub>i</sub>, b<sub>i</sub>]` 表示一个坐标轴平行的矩形。这个矩形的左下顶点是 `(x<sub>i</sub>, y<sub>i</sub>)` ，右上顶点是 `(a<sub>i</sub>, b<sub>i</sub>)` 。

如果所有矩形一起精确覆盖了某个矩形区域，则返回 `true` ；否则，返回 `false` 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/03/27/perectrec1-plane.jpg)

```
输入：rectangles = [[1,1,3,3],[3,1,4,2],[3,2,4,4],[1,3,2,4],[2,3,3,4]]
输出：true
解释：5 个矩形一起可以精确地覆盖一个矩形区域。 
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/03/27/perfectrec2-plane.jpg)

```
输入：rectangles = [[1,1,2,3],[1,3,2,4],[3,1,4,2],[3,2,4,4]]
输出：false
解释：两个矩形之间有间隔，无法覆盖成一个矩形。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/03/27/perfecrrec4-plane.jpg)

```
输入：rectangles = [[1,1,3,3],[3,1,4,2],[1,3,2,4],[2,2,4,4]]
输出：false
解释：因为中间有相交区域，虽然形成了矩形，但不是精确覆盖。
```

<strong>提示：</strong>

- `1 <= rectangles.length <= 2 * 10⁴`

- `rectangles[i].length == 4`

- `-10⁵<= x<sub>i</sub>< a<sub>i</sub><= 10⁵`

- `-10⁵<= y<sub>i</sub>< b<sub>i</sub><= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**完美矩形**。它被标记为「几何、数组、哈希表、数学」，难度为「困难」。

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
    def isRectangleCover(self, rectangles: list[list[int]]) -> bool:
        area = 0
        corners = set()
        for x1, y1, x2, y2 in rectangles:
            area += (x2 - x1) * (y2 - y1)
            for pt in ((x1, y1), (x1, y2), (x2, y1), (x2, y2)):
                if pt in corners:
                    corners.remove(pt)
                else:
                    corners.add(pt)
        if len(corners) != 4:
            return False
        xs = sorted({p[0] for p in corners})
        ys = sorted({p[1] for p in corners})
        x1, x2 = xs[0], xs[-1]
        y1, y2 = ys[0], ys[-1]
        return area == (x2 - x1) * (y2 - y1) and set(corners) == {(x1, y1), (x1, y2), (x2, y1), (x2, y2)}

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 5 行：`for x1, y1, x2, y2 in rectangles:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 13 行 `return False`；第 18 行 `return area == (x2 - x1) * (y2 - y1) and set(corners) == {(x1, y` |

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
    A["读题：完美矩形"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

