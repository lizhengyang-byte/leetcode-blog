---
title: "1240. 铺瓷砖"
problem_id: "1240"
slug: "tiling-a-rectangle-with-the-fewest-squares"
difficulty: "困难"
category: "回溯与搜索"
tags: ["回溯"]
language: "Python 3"
source: "https://leetcode.cn/problems/tiling-a-rectangle-with-the-fewest-squares/"
generated: "2026-12-04"
---

# 1240. 铺瓷砖

> **难度**：困难　**主题**：回溯　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/tiling-a-rectangle-with-the-fewest-squares/)

## 一、题意与约束

给定一个大小为 `n` x `m` 的长方形，返回贴满矩形所需的整数边正方形的最小数量。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/10/25/sample_11_1592.png)

```
输入：n = 2, m = 3
输出：3
解释：需要 3 个正方形来覆盖长方形。
 2 个 1x1 的正方形
 1 个 2x2 的正方形
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/10/25/sample_22_1592.png)

```
输入：n = 5, m = 8
输出：5
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/10/25/sample_33_1592.png)

```
输入：n = 11, m = 13
输出：6
```

<strong>提示：</strong>

- `1 <= n, m <= 13`

## 二、思考过程

先抓住题目的对象与目标：**铺瓷砖**。它被标记为「回溯」，难度为「困难」。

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
    def tilingRectangle(self, n, m):
        if n > m:
            n, m = m, n
        self.best = n * m
        heights = [0] * m
        def dfs(count):
            if count >= self.best:
                return
            mn = min(heights)
            if mn == n:
                self.best = count
                return
            idx = heights.index(mn)
            width = 0
            while idx + width < m and heights[idx + width] == mn:
                width += 1
            for size in range(min(width, n - mn), 0, -1):
                for k in range(idx, idx + size):
                    heights[k] += size
                dfs(count + 1)
                for k in range(idx, idx + size):
                    heights[k] -= size
        dfs(0)
        return self.best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 4 处循环；首个循环在第 16 行：`while idx + width < m and heights[idx + width] == mn:` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 9 行 `return`；第 13 行 `return` |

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
    A["读题：铺瓷砖"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

