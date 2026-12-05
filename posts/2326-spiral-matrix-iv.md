---
title: "2326. 螺旋矩阵 IV"
problem_id: "2326"
slug: "spiral-matrix-iv"
difficulty: "中等"
category: "矩阵与网格"
tags: ["数组", "链表", "矩阵", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/spiral-matrix-iv/"
generated: "2026-12-05"
---

# 2326. 螺旋矩阵 IV

> **难度**：中等　**主题**：数组 · 链表 · 矩阵 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/spiral-matrix-iv/)

## 一、题意与约束

给你两个整数：`m` 和 `n` ，表示矩阵的维数。

另给你一个整数链表的头节点 `head` 。

请你生成一个大小为 `m x n` 的螺旋矩阵，矩阵包含链表中的所有整数。链表中的整数从矩阵 <strong>左上角</strong> 开始、<strong>顺时针</strong>按 <strong>螺旋</strong> 顺序填充。如果还存在剩余的空格，则用 `-1` 填充。

返回生成的矩阵。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/05/09/ex1new.jpg)

```
输入：m = 3, n = 5, head = [3,0,2,6,8,1,7,9,4,2,5,5,0]
输出：[[3,0,2,6,8],[5,0,-1,-1,1],[5,2,4,9,7]]
解释：上图展示了链表中的整数在矩阵中是如何排布的。
注意，矩阵中剩下的空格用 -1 填充。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2022/05/11/ex2.jpg)

```
输入：m = 1, n = 4, head = [0,1,2]
输出：[[0,1,2,-1]]
解释：上图展示了链表中的整数在矩阵中是如何从左到右排布的。 
注意，矩阵中剩下的空格用 -1 填充。
```

<strong>提示：</strong>

- `1 <= m, n <= 10⁵`

- `1 <= m * n <= 10⁵`

- 链表中节点数目在范围 `[1, m * n]` 内

- `0 <= Node.val <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**螺旋矩阵 IV**。它被标记为「数组、链表、矩阵、模拟」，难度为「中等」。

第一层思考：网格是隐式图：每个格子是顶点，上下左右是边。方向数组把邻居枚举标准化，访问标记防止重复。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **矩阵与网格**。形式化建模如下：

网格 $G$ 的顶点为 $(i,j)$，边连接四邻域：
$$(i,j)\sim(i\pm1,j),\quad(i,j)\sim(i,j\pm1).$$
对每个格子做常数次转移，总代价 $O(mn)$；方向数组把邻居枚举写成统一形式。

![矩阵与网格结构示意图](../assets/diagrams/matrix.svg)

*图：网格是隐式图，方向数组枚举四邻。*

## 四、算法设计

1. 定义方向数组
2. 遍历每个格子
3. 向合法邻居转移
4. 汇总目标格

## 五、代码实现

```python3
class Solution:
    def spiralMatrix(self, m, n, head):
        grid=[[-1]*n for _ in range(m)]
        vals=[]
        while head: vals.append(head.val); head=head.next
        k=0; top,bot,left,right=0,m-1,0,n-1
        while top<=bot and left<=right:
            for j in range(left,right+1):
                grid[top][j]=vals[k] if k<len(vals) else -1; k+=1
            top+=1
            for i in range(top,bot+1):
                grid[i][right]=vals[k] if k<len(vals) else -1; k+=1
            right-=1
            if top<=bot:
                for j in range(right,left-1,-1):
                    grid[bot][j]=vals[k] if k<len(vals) else -1; k+=1
                bot-=1
            if left<=right:
                for i in range(bot,top-1,-1):
                    grid[i][left]=vals[k] if k<len(vals) else -1; k+=1
                left+=1
        return grid
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 3 行：`grid=[[-1]*n for _ in range(m)]` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 22 行 `return grid` |

代码的骨架是“维护 矩阵与网格 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个格子只由邻居转移一次，访问标记保证不重复；按拓扑顺序（行优先或 BFS 层）递推不漏状态。

## 八、复杂度分析

- **时间**：O(mn)（每个格子常数次访问）
- **空间**：O(mn) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 边界越界
- 起点/终点是否为障碍
- 重复访问

## 十、算法地图

```mermaid
flowchart LR
    A["读题：螺旋矩阵 IV"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

