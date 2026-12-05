---
title: "4023. 电梯请求 II"
problem_id: "4023"
slug: "elevator-requests-ii"
difficulty: "困难"
category: "动态规划"
tags: ["数组", "动态规划", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/elevator-requests-ii/"
generated: "2026-12-05"
---

# 4023. 电梯请求 II

> **难度**：困难　**主题**：数组 · 动态规划 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/elevator-requests-ii/)

## 一、题意与约束

给你一个整数 `n` 表示一栋建筑的楼层数，楼层编号从 0 到 `n - 1` 。

同时给你一个整数 `start` ，表示电梯的起始楼层，以及一个整数数组 `requests` ，其中 `requests[i]` 是电梯需要到达的楼层。`requests` 中的所有楼层都是 <strong>互不相同</strong> 的。

在时间 0 ，电梯在楼层 `start` ，所有请求都是 <strong>同时</strong> 发出的。

在所有请求被处理完之前的每一秒钟，电梯 <strong>恰好</strong> 移动一层，可以是 <strong>向上</strong> 也可以是 <strong>向下</strong> 。当电梯到达请求的楼层时，该请求会被 <strong>立即</strong> 处理。如果 `start` 出现在 `requests` 中，则该请求在时间 0 被处理。

对于每个未被处理的请求，每一秒钟你会受到 1 点惩罚。等价地说，在时间 `t` 处理一个请求，它对总惩罚的贡献是 `t` 。

返回处理所有请求所需的 <strong>最小</strong> 总惩罚。

<strong>示例 1：</strong>

<strong>输入：</strong> n = 6, start = 4, requests = [1,5]

<strong>输出：</strong> 6

<strong>解释：</strong>

- 从楼层 4（`start`）移动到楼层 5 需要 1 秒。楼层 5 的惩罚是 1 。

- 从楼层 5 移动到楼层 1 需要 4 秒。楼层 1 的惩罚是 5 。

因此，总惩罚是 `1 + 5 = 6` 。

<strong>示例 2：</strong>

<strong>输入：</strong> n = 8, start = 3, requests = [3,7,1]

<strong>输出：</strong> 10

<strong>解释：</strong>

- 楼层 3（`start`）会被立即处理。楼层 3 的惩罚是 0 。

- 从楼层 3 移动到楼层 1 需要 2 秒。楼层 1 的惩罚是 2 。

- 从楼层 1 移动到楼层 7 需要 6 秒。楼层 7 的惩罚是 8 。

因此，总惩罚是 `0 + 2 + 8 = 10` 。

<strong>示例 3：</strong>

<strong>输入：</strong> n = 10, start = 5, requests = [0,2,9]

<strong>输出：</strong> 22

<strong>解释：</strong>

- 从楼层 5（`start`）移动到楼层 2 需要 3 秒。楼层 2 的惩罚是 3 。

- 从楼层 2 移动到楼层 0 需要 2 秒。楼层 0 的惩罚是 5 。

- 从楼层 0 移动到楼层 9 需要 9 秒。楼层 9 的惩罚是 14 。

因此，总惩罚是 `3 + 5 + 14 = 22` 。

<strong>提示：</strong>

- `1 <= n <= 10⁹`

- `1 <= requests.length <= 1500`

- `0 <= start, requests[i] <= n - 1`

- `requests` 中的所有值都是 <strong>互不相同</strong> 的。

## 二、思考过程

先抓住题目的对象与目标：**电梯请求 II**。它被标记为「数组、动态规划、排序」，难度为「困难」。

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
    def elevatorRequests(self, n: int, start: int, requests: list[int]) -> int:
        reqs = set(requests)
        pts = sorted(reqs | {start})
        m = len(pts)
        sidx = pts.index(start)
        k = len(reqs)
        off = 0 if start in reqs else 1
        INF = float('inf')
        cur = {(sidx, sidx): [0, 0]}
        best = INF
        for length in range(1, m + 1):
            nxt = {}
            for key, val in cur.items():
                l, r = key
                cl, cr = val
                cnt = length - off
                if cnt >= k:
                    v = cl if cl < cr else cr
                    if v < best:
                        best = v
                    continue
                unserved = k - cnt
                if l > 0:
                    cand = []
                    if cl < INF:
                        cand.append(cl + (pts[l] - pts[l - 1]) * unserved)
                    if cr < INF:
                        cand.append(cr + (pts[r] - pts[l - 1]) * unserved)
                    if cand:
                        nv = min(cand)
                        nk = (l - 1, r)
                        p = nxt.get(nk)
                        if p is None:
                            nxt[nk] = [nv, INF]
                        elif nv < p[0]:
                            p[0] = nv
                if r < m - 1:
                    cand = []
                    if cr < INF:
                        cand.append(cr + (pts[r + 1] - pts[r]) * unserved)
                    if cl < INF:
                        cand.append(cl + (pts[r + 1] - pts[l]) * unserved)
                    if cand:
                        nv = min(cand)
                        nk = (l, r + 1)
                        p = nxt.get(nk)
                        if p is None:
                            nxt[nk] = [INF, nv]
                        elif nv < p[1]:
                            p[1] = nv
            cur = nxt
            if not cur:
                break
        return int(best)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 12 行：`for length in range(1, m + 1):` |
| 分支 | 17 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 55 行 `return int(best)` |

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
    A["读题：电梯请求 II"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

