---
title: "LCP 10. 二叉树任务调度"
problem_id: "LCP 10"
slug: "er-cha-shu-ren-wu-diao-du"
difficulty: "困难"
category: "动态规划"
tags: ["树", "深度优先搜索", "动态规划", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/er-cha-shu-ren-wu-diao-du/"
generated: "2026-12-05"
---

# LCP 10. 二叉树任务调度

> **难度**：困难　**主题**：树 · 深度优先搜索 · 动态规划 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/er-cha-shu-ren-wu-diao-du/)

## 一、题意与约束

任务调度优化是计算机性能优化的关键任务之一。在任务众多时，不同的调度策略可能会得到不同的总体执行时间，因此寻求一个最优的调度方案是非常有必要的。

通常任务之间是存在依赖关系的，即对于某个任务，你需要先<strong>完成</strong>他的前导任务（如果非空），才能开始执行该任务。<strong>我们保证任务的依赖关系是一棵二叉树，</strong>其中 `root` 为根任务，`root.left` 和 `root.right` 为他的两个前导任务（可能为空），`root.val` 为其自身的执行时间。

在一个 CPU 核执行某个任务时，我们可以在任何时刻暂停当前任务的执行，并保留当前执行进度。在下次继续执行该任务时，会从之前停留的进度开始继续执行。暂停的时间可以不是整数。

现在，系统有<strong>两个</strong> CPU 核，即我们可以同时执行两个任务，但是同一个任务不能同时在两个核上执行。给定这颗任务树，请求出所有任务执行完毕的最小时间。

<strong>示例 1：</strong>

![image.png](https://pic.leetcode.cn/3522fbf8ce4ebb20b79019124eb9870109fdfe97fe9da99f6c20c07ceb1c60b3-image.png)

输入：root = [47, 74, 31]

输出：121

解释：根节点的左右节点可以并行执行31分钟，剩下的43+47分钟只能串行执行，因此总体执行时间是121分钟。

<strong>示例 2：</strong>

![image.png](https://pic.leetcode.cn/13accf172ee4a660d241e25901595d55b759380b090890a17e6e7bd51a143e3f-image.png)

输入：root = [15, 21, null, 24, null, 27, 26]

输出：87

<strong>示例 3：</strong>

![image.png](https://pic.leetcode.cn/bef743a12591aafb9047dd95d335b8083dfa66e8fdedc63f50fd406b4a9d163a-image.png)

输入：root = [1,3,2,null,null,4,4]

输出：7.5

<strong>限制：</strong>

- `1 <= 节点数量 <= 1000`

- `1 <= 单节点执行时间 <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**二叉树任务调度**。它被标记为「树、深度优先搜索、动态规划、二叉树」，难度为「困难」。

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
    def minimalExecTime(self, root):
        def dfs(node):
            if not node:
                return (0.0, 0.0)
            sl, tl = dfs(node.left)
            sr, tr = dfs(node.right)
            s = sl + sr + node.val
            t = node.val + max(tl, tr, (sl + sr) / 2.0)
            return (s, t)
        return dfs(root)[1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 2 行：`# Definition for a binary tree node.` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 13 行 `return (0.0, 0.0)`；第 18 行 `return (s, t)` |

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
    A["读题：二叉树任务调度"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

