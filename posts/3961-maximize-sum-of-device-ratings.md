---
title: "3961. 设备评分的最大和"
problem_id: "3961"
slug: "maximize-sum-of-device-ratings"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-sum-of-device-ratings/"
generated: "2026-12-04"
---

# 3961. 设备评分的最大和

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-sum-of-device-ratings/)

## 一、题意与约束

给你一个大小为 `m × n` 的二维整数数组 `units`，其中 `units[i][j]` 表示第 `i` 个设备中第 `j` 个单元的容量。每个设备 <strong>恰好</strong> 包含 `n` 个单元。

设备的 <strong>评分</strong> 是其所有单元中的 <strong>最小</strong> 容量。

你可以执行以下操作任意次（包括零次）：

- 选择一个以前 <strong>从未</strong> 被用作源的设备 `i`。

- 从设备 `i` 中 <strong>恰好</strong> 移除一个单元，并将其添加到 <strong>任意</strong> 其他设备中。

- 然后将设备 `i` 标记为已使用，这样它就不能再被选作源。

返回在进行任意次数的此类操作后，所有设备的评分之和的 <strong>最大</strong> 可能值。

<strong>注意：</strong>

- 设备可以接收来自多个设备的单元，无论它们是否已被选择过。

- 空设备的评分为 0。

<strong>示例 1：</strong>

<strong>输入：</strong> units = [[1,3],[2,2]]

<strong>输出：</strong> 4

<strong>解释：</strong>

- 选择设备 `i = 0` 并将 `units[0][0] = 1` 转移到设备 `i = 1`。

- 转移后，评分为：

- 设备 `0 = [3]`：`rating[0] = 3`

- 设备 `1 = [2, 2,1]`：`rating[1] = 1`

- 因此，评分之和为 `3 + 1 = 4`。

<strong>示例 2：</strong>

<strong>输入：</strong> units = [[1,2,3],[4,5,6]]

<strong>输出：</strong> 6

<strong>解释：</strong>

- 选择设备 `i = 1` 并将 `units[1][0] = 4` 转移到设备 `i = 0`。

- 转移后，评分为：

- 设备 `0 = [1, 2, 3,4]`：`rating[0] = 1`

- 设备 `1 = [5, 6]`：`rating[1] = 5`

- 因此，评分之和为 `1 + 5 = 6`。

<strong>示例 3：</strong>

<strong>输入：</strong> units = [[5,5,5],[1,1,1]]

<strong>输出：</strong> 6

<strong>解释：</strong>

- 没有任何转移能增加评分之和。因此，评分之和为 `5 + 1 = 6`。

<strong>提示：</strong>

- `1 <= m == units.length <= 10⁵`

- `1 <= n == units[i].length <= 10⁵`

- `m * n <= 2 * 10⁵`

- `1 <= units[i][j] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**设备评分的最大和**。它被标记为「基础算法」，难度为「中等」。

第一层思考：先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **综合算法**。形式化建模如下：

将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。

![综合算法结构示意图](../assets/diagrams/general.svg)

*图：四步框架：形式化、建模、求解、验证。*

## 四、算法设计

1. 形式化输入输出
2. 选择状态表示
3. 迭代或递归求解
4. 验证边界

## 五、代码实现

```python3

class Solution:
    def maxRatings(self, units: List[List[int]]) -> int:
        m = len(units)
        mins = []
        secs = []
        for u in units:
            su = sorted(u)
            mins.append(su[0])
            secs.append(su[1] if len(su) > 1 else None)
        base = sum(mins)
        ds = [secs[i] - mins[i] if secs[i] is not None else 0 for i in range(m)]
        sumD_all = sum(ds)
        g = min(mins)
        best = base + sumD_all  # cannot happen exactly, but upper bound; will be replaced
        best = base
        # global two smallest of secs (excluding None) and of (ds + mins)
        sec_pairs = sorted((secs[i], i) for i in range(m) if secs[i] is not None)
        bm_pairs = sorted((ds[i] + mins[i], i) for i in range(m))
        for Gi in range(m):
            if mins[Gi] != g:
                continue
            cand = base + sumD_all - ds[Gi]
            if cand > best:
                best = cand
            sG = secs[Gi]
            if sG is None or m < 2:
                continue
            sumD = sumD_all - ds[Gi]
            c1 = base + (sG - g) + sumD
            # variant A: receiver j in S, value = c1 - (secs_j - g)
            for val, idx in sec_pairs[:3]:
                if idx == Gi:
                    continue
                cand = c1 - (val - g)
                if cand > best:
                    best = cand
                break
            # variant B: receiver j not in S, value = c1 - ((ds_j+mins_j) - g)
            for val, idx in bm_pairs[:3]:
                if idx == Gi:
                    continue
                cand = c1 - (val - g)
                if cand > best:
                    best = cand
                break
        if m == 1:
            return base
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 7 行：`for u in units:` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 48 行 `return base`；第 49 行 `return best` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：设备评分的最大和"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

