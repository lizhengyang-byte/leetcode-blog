---
title: "3669. K 因数分解"
problem_id: "3669"
slug: "balanced-k-factor-decomposition"
difficulty: "中等"
category: "回溯与搜索"
tags: ["数学", "回溯", "数论"]
language: "Python 3"
source: "https://leetcode.cn/problems/balanced-k-factor-decomposition/"
generated: "2026-12-04"
---

# 3669. K 因数分解

> **难度**：中等　**主题**：数学 · 回溯 · 数论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/balanced-k-factor-decomposition/)

## 一、题意与约束

给你两个整数 `n` 和 `k`。

将数字 `n` <strong>恰好</strong> 分割成 `k` 个正整数，使得这些整数的 <strong>乘积 等于</strong> `n`。

返回 <strong>任一</strong> 分割方案，使得这些数字中 <strong>最大值</strong>和 <strong>最小值</strong>之间的差值<strong>最小化</strong>。结果可以以任意顺序返回。

<strong>示例 1：</strong>

<strong>输入：</strong>n = 100, k = 2

<strong>输出：</strong>[10,10]

<strong>解释：</strong>

分割方案 `[10, 10]` 的结果是 `10 * 10 = 100`，且最大值与最小值的差值为 0，这是最小可能值。

<strong>示例 2：</strong>

<strong>输入：</strong>n = 44, k = 3

<strong>输出：</strong>[2,2,11]

<strong>解释：</strong>

- 分割方案 `[1, 1, 44]` 的差值为 43

- 分割方案 `[1, 2, 22]` 的差值为 21

- 分割方案 `[1, 4, 11]` 的差值为 10

- 分割方案 `[2, 2, 11]` 的差值为 9

因此，`[2, 2, 11]` 是最优分割方案，其差值最小，为 9。

<strong>提示：</strong>

- `4 <= n <= 10⁵`

- `2 <= k <= 5`

- `k` 严格小于 `n` 的正因数的总数。

## 二、思考过程

先抓住题目的对象与目标：**K 因数分解**。它被标记为「数学、回溯、数论」，难度为「中等」。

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
from typing import List
class Solution:
    def minDifference(self, n: int, k: int) -> List[int]:
        divs = []
        d = 1
        while d * d <= n:
            if n % d == 0:
                divs.append(d)
                if d * d != n:
                    divs.append(n // d)
            d += 1
        divs.sort()
        best = [None, None]

        def dfs(rem, cnt, last, path):
            nonlocal best
            if cnt == 1:
                if rem < last:
                    return
                vals = path + [rem]
                diff = max(vals) - min(vals)
                if best[0] is None or diff < best[0]:
                    best[0] = diff
                    best[1] = vals
                return
            for v in divs:
                if v < last or v > rem:
                    if v > rem:
                        break
                    continue
                if rem % v:
                    continue
                dfs(rem // v, cnt - 1, v, path + [v])

        dfs(n, k, 1, [])
        return best[1]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 6 行：`while d * d <= n:` |
| 分支 | 8 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 搜索函数展开状态空间 |
| 返回 | 第 19 行 `return`；第 25 行 `return` |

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
    A["读题：K 因数分解"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

