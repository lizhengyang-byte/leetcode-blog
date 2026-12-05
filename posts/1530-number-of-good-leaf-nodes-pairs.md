---
title: "1530. 好叶子节点对的数量"
problem_id: "1530"
slug: "number-of-good-leaf-nodes-pairs"
difficulty: "中等"
category: "动态规划"
tags: ["树", "深度优先搜索", "二叉树", "树形 DP"]
language: "Python 3"
source: "https://leetcode.cn/problems/number-of-good-leaf-nodes-pairs/"
generated: "2026-12-05"
---

# 1530. 好叶子节点对的数量

> **难度**：中等　**主题**：树 · 深度优先搜索 · 二叉树 · 树形 DP　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/number-of-good-leaf-nodes-pairs/)

## 一、题意与约束

给你二叉树的根节点 `root` 和一个整数 `distance` 。

如果二叉树中两个 <strong>叶</strong> 节点之间的 <strong>最短路径长度</strong> 小于或者等于 `distance` ，那它们就可以构成一组 <strong>好叶子节点对</strong> 。

返回树中 <strong>好叶子节点对的数量</strong> 。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/26/e1.jpg)

```
输入：root = [1,2,3,null,4], distance = 3
输出：1
解释：树的叶节点是 3 和 4 ，它们之间的最短路径的长度是 3 。这是唯一的好叶子节点对。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/26/e2.jpg)

```
输入：root = [1,2,3,4,5,6,7], distance = 3
输出：2
解释：好叶子节点对为 [4,5] 和 [6,7] ，最短路径长度都是 2 。但是叶子节点对 [4,6] 不满足要求，因为它们之间的最短路径长度为 4 。
```

<strong>示例 3：</strong>

```
输入：root = [7,1,4,6,null,5,3,null,null,null,null,null,2], distance = 3
输出：1
解释：唯一的好叶子节点对是 [2,5] 。
```

<strong>示例 4：</strong>

```
输入：root = [100], distance = 1
输出：0
```

<strong>示例 5：</strong>

```
输入：root = [1,1,1], distance = 2
输出：1
```

<strong>提示：</strong>

- `tree` 的节点数在 `[1, 2^10]` 范围内。

- 每个节点的值都在 `[1, 100]` 之间。

- `1 <= distance <= 10`

## 二、思考过程

先抓住题目的对象与目标：**好叶子节点对的数量**。它被标记为「树、深度优先搜索、二叉树、树形 DP」，难度为「中等」。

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
class Solution:
    def countPairs(self, root, distance):
        ans = 0
        def dfs(node):
            nonlocal ans
            if node is None:
                return []
            if node.left is None and node.right is None:
                return [0]
            left = dfs(node.left)
            right = dfs(node.right)
            for a in left:
                for b in right:
                    if a + b + 2 <= distance:
                        ans += 1
            res = []
            for d in left:
                if d + 1 < distance:
                    res.append(d + 1)
            for d in right:
                if d + 1 < distance:
                    res.append(d + 1)
            return res
        dfs(root)
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 12 行：`for a in left:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 7 行 `return []`；第 9 行 `return [0]` |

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
    A["读题：好叶子节点对的数量"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

