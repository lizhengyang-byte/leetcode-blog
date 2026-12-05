---
title: "1992. 找到所有的农场组"
problem_id: "1992"
slug: "find-all-groups-of-farmland"
difficulty: "中等"
category: "回溯与搜索"
tags: ["深度优先搜索", "广度优先搜索", "数组", "矩阵"]
language: "Python 3"
source: "https://leetcode.cn/problems/find-all-groups-of-farmland/"
generated: "2026-12-05"
---

# 1992. 找到所有的农场组

> **难度**：中等　**主题**：深度优先搜索 · 广度优先搜索 · 数组 · 矩阵　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/find-all-groups-of-farmland/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始，大小为 `m x n` 的二进制矩阵 `land` ，其中 `0` 表示一单位的森林土地，`1` 表示一单位的农场土地。

为了让农场保持有序，农场土地之间以矩形的 <strong>农场组</strong> 的形式存在。每一个农场组都 <strong>仅</strong> 包含农场土地。且题目保证不会有两个农场组相邻，也就是说一个农场组中的任何一块土地都 <strong>不会</strong> 与另一个农场组的任何一块土地在四个方向上相邻。

`land` 可以用坐标系统表示，其中 `land` 左上角坐标为 `(0, 0)` ，右下角坐标为 `(m-1, n-1)` 。请你找到所有 <strong>农场组</strong> 最左上角和最右下角的坐标。一个左上角坐标为 `(r<sub>1</sub>, c<sub>1</sub>)` 且右下角坐标为 `(r<sub>2</sub>, c<sub>2</sub>)` 的 <strong>农场组</strong> 用长度为 4 的数组 `[r<sub>1</sub>, c<sub>1</sub>, r<sub>2</sub>, c<sub>2</sub>]` 表示。

请你返回一个二维数组，它包含若干个长度为 4 的子数组，每个子数组表示 `land` 中的一个 <strong>农场组</strong> 。如果没有任何农场组，请你返回一个空数组。可以以 <strong>任意顺序</strong> 返回所有农场组。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/07/27/screenshot-2021-07-27-at-12-23-15-copy-of-diagram-drawio-diagrams-net.png)

```
输入：land = [[1,0,0],[0,1,1],[0,1,1]]
输出：[[0,0,0,0],[1,1,2,2]]
解释：
第一个农场组的左上角为 land[0][0] ，右下角为 land[0][0] 。
第二个农场组的左上角为 land[1][1] ，右下角为 land[2][2] 。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/07/27/screenshot-2021-07-27-at-12-30-26-copy-of-diagram-drawio-diagrams-net.png)

```
输入：land = [[1,1],[1,1]]
输出：[[0,0,1,1]]
解释：
第一个农场组左上角为 land[0][0] ，右下角为 land[1][1] 。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/07/27/screenshot-2021-07-27-at-12-32-24-copy-of-diagram-drawio-diagrams-net.png)

```
输入：land = [[0]]
输出：[]
解释：
没有任何农场组。
```

<strong>提示：</strong>

- `m == land.length`

- `n == land[i].length`

- `1 <= m, n <= 300`

- `land` 只包含 `0` 和 `1` 。

- 农场组都是 <strong>矩形</strong> 的形状。

## 二、思考过程

先抓住题目的对象与目标：**找到所有的农场组**。它被标记为「深度优先搜索、广度优先搜索、数组、矩阵」，难度为「中等」。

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
    def findFarmland(self, land):
        m=len(land); n=len(land[0]); res=[]
        for i in range(m):
            for j in range(n):
                if land[i][j]==1:
                    a,b=i,j
                    x=i
                    while x<m and land[x][j]==1: x+=1
                    y=j
                    while y<n and land[i][y]==1: y+=1
                    for r in range(i,x):
                        for c in range(j,y): land[r][c]=0
                    res.append([i,j,x-1,y-1])
        return res
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 4 行：`for i in range(m):` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return res` |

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
    A["读题：找到所有的农场组"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

