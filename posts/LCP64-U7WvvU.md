---
title: "LCP 64. 二叉树灯饰"
problem_id: "LCP 64"
slug: "U7WvvU"
difficulty: "中等"
category: "动态规划"
tags: ["树", "深度优先搜索", "动态规划", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/U7WvvU/"
generated: "2026-12-05"
---

# LCP 64. 二叉树灯饰

> **难度**：中等　**主题**：树 · 深度优先搜索 · 动态规划 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/U7WvvU/)

## 一、题意与约束

「力扣嘉年华」的中心广场放置了一个巨型的二叉树形状的装饰树。每个节点上均有一盏灯和三个开关。节点值为 `0` 表示灯处于「关闭」状态，节点值为 `1` 表示灯处于「开启」状态。每个节点上的三个开关各自功能如下：
- 开关 `1`：切换当前节点的灯的状态；
- 开关 `2`：切换 **以当前节点为根** 的子树中，所有节点上的灯的状态，；
- 开关 `3`：切换 **当前节点及其左右子节点**（若存在的话） 上的灯的状态；

给定该装饰的初始状态 `root`，请返回最少需要操作多少次开关，可以关闭所有节点的灯。

**示例 1：**
>输入：`root = [1,1,0,null,null,null,1]`
>
>输出：`2`
>
>解释：以下是最佳的方案之一，如图所示
![b71b95bf405e3b223e00b2820a062ba4.gif](https://pic.leetcode.cn/1629357030-GSbzpY-b71b95bf405e3b223e00b2820a062ba4.gif){:width="300px"}

**示例 2：**
>输入：`root = [1,1,1,1,null,null,1]`
>
>输出：`1`
>
>解释：以下是最佳的方案，如图所示
![a4091b6448a0089b4d9e8f0390ff9ac6.gif](https://pic.leetcode.cn/1629356950-HZsKZC-a4091b6448a0089b4d9e8f0390ff9ac6.gif){:width="300px"}

**示例 3：**
>输入：`root = [0,null,0]`
>
>输出：`0`
>
>解释：无需操作开关，当前所有节点上的灯均已关闭

**提示：**
- `1 <= 节点个数 <= 10^5`
- `0 <= Node.val <= 1`

## 二、思考过程

先抓住题目的对象与目标：**二叉树灯饰**。它被标记为「树、深度优先搜索、动态规划、二叉树」，难度为「中等」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def closeLampInTree(self, root) -> int:
        memo = {}

        def dfs(node, s2, s3):
            if not node:
                return 0
            key = (id(node), s2, s3)
            if key in memo:
                return memo[key]
            on = (node.val == 1) == (s2 == s3)
            L = node.left
            R = node.right
            if on:
                r1 = dfs(L, s2, False) + dfs(R, s2, False) + 1
                r2 = dfs(L, not s2, False) + dfs(R, not s2, False) + 1
                r3 = dfs(L, s2, True) + dfs(R, s2, True) + 1
                r123 = dfs(L, not s2, True) + dfs(R, not s2, True) + 3
                ans = min(r1, r2, r3, r123)
            else:
                r0 = dfs(L, s2, False) + dfs(R, s2, False)
                r12 = dfs(L, not s2, False) + dfs(R, not s2, False) + 2
                r13 = dfs(L, s2, True) + dfs(R, s2, True) + 2
                r23 = dfs(L, not s2, True) + dfs(R, not s2, True) + 2
                ans = min(r0, r12, r13, r23)
            memo[key] = ans
            return ans

        return dfs(root, False, False)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 1 行：`# Definition for a binary tree node.` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态；哈希容器去重/索引；搜索函数展开状态空间 |
| 返回 | 第 14 行 `return 0`；第 17 行 `return memo[key]` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：二叉树灯饰"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

