---
title: "4009. 最小化最大可能等待时间"
problem_id: "4009"
slug: "minimum-possible-maximum-waiting-time"
difficulty: "困难"
category: "动态规划"
tags: ["记忆化", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-possible-maximum-waiting-time/"
generated: "2026-12-05"
---

# 4009. 最小化最大可能等待时间

> **难度**：困难　**主题**：记忆化 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-possible-maximum-waiting-time/)

## 一、题意与约束

给你一个整数数组 `demand`，其中 `demand[i]` 是第 `i` 辆车需要的燃料量。

同时给你一个长度为 2 的整数数组 `fuel`。有 <strong>恰好</strong> 两个加油机，编号为 0 和 1，其中 `fuel[j]` 是加油机 `j` 中可用的初始燃料量。

允许车辆按 <strong>递增</strong> 的下标顺序开始加油。第 0 辆车在时间 0 被允许加油，对于每个 `i > 0`，第 `i` 辆车 <strong>恰好</strong> 在第 `i - 1` 辆车开始加油时被允许加油。

加油过程遵循以下规则：

- 每个加油机一次 <strong>最多</strong> 只能服务一辆车。

- 只有当加油机空闲且剩余燃料 <strong>至少</strong> 为 `demand[i]` 时，车辆才能在该加油机开始加油。

- 汽车等待所选加油机空闲后 <strong>立即</strong> 开始加油。它不能切换加油机或在所选加油机空闲后故意等待。

- 给一辆车加油需要 `demand[i]` 秒，并将该加油机的剩余燃料减少 `demand[i]`。

- 一旦开始，加油过程不能被中断。

- 当两个加油机都空闲时，如果没有任何一个加油机的剩余燃料 <strong>至少</strong> 为 `demand[i]`，则过程终止，且无法再服务更多车辆。

车辆的 <strong>等待时间</strong> 是从它被允许开始加油到实际开始加油之间的时间。

在 <strong>最大化</strong> 被服务车辆数量的所有分配方案中，返回所有被服务车辆中 <strong>最大</strong> 等待时间的 <strong>最小</strong> 可能值。如果没有车辆可以被服务，返回 -1。

<strong>示例 1：</strong>

<strong>输入：</strong> demand = [6,8,4,6,5], fuel = [16,13]

<strong>输出：</strong> 6

<strong>解释：</strong>

| 车辆 | 被允许的时间 | 开始加油的时间 | 使用的加油机 | 开始前的剩余燃料 （加油机 0，加油机 1） | 等待时间 |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | (16, 13) | 0 |
| 1 | 0 | 0 | 1 | (10, 13) | 0 |
| 2 | 0 | 6 | 0 | (10, 5) | 6 |
| 3 | 6 | 10 | 0 | (6, 5) | 4 |
| 4 | 10 | 10 | 1 | (0, 5) | 0 |

因此，所有 5 辆车都得到了服务，最大等待时间为 6。

为了服务所有 5 辆车，加油机 0 必须服务 `demand` 为 6、4 和 6 的车辆，而加油机 1 必须服务 `demand` 为 8 和 5 的车辆。因此，车辆 2 必须等到时间 6 才能让加油机 0 空闲，所以任何服务所有 5 辆车的分配方案，其最大等待时间都不可能小于 6。

<strong>示例 2：</strong>

<strong>输入：</strong> demand = [10,15], fuel = [12,17]

<strong>输出：</strong> 0

<strong>解释：</strong>

- 在时间 0，车辆 0 被允许，并开始使用加油机 0 加油。

- 车辆 1 在时间 0（当车辆 0 开始时）被允许，并立即开始使用加油机 1 加油。

- 两辆车都无需等待就开始加油，所以最大等待时间是 0。

<strong>示例 3：</strong>

<strong>输入：</strong> demand = [10,5], fuel = [8,8]

<strong>输出：</strong> -1

<strong>解释：</strong>

- 在时间 0，车辆 0 被允许。然而，没有任何一个加油机有足够的燃料来服务它，所以过程立即终止。

- 没有车辆被服务，所以答案是 -1。

<strong>提示：</strong>

- `1 <= demand.length <= 50`

- `1 <= demand[i] <= 20`

- `fuel.length == 2`

- `1 <= fuel[i] <= 50`

## 二、思考过程

先抓住题目的对象与目标：**最小化最大可能等待时间**。它被标记为「记忆化、数组、动态规划」，难度为「困难」。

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
    def minMaxWaitingTime(self, demand: list[int], fuel: list[int]) -> int:
        if demand[0] > max(fuel):
            return -1
        INF=10**9
        S=51*21*21
        def enc(f1,t1,t2): return (f1*21+t1)*21+t2
        dp=[INF]*S; ndp=[INF]*S
        start=enc(fuel[0],0,0)
        dp[start]=0; cur=[start]; used=0; fuel_sum=fuel[0]+fuel[1]
        for d in demand:
            nxt=[]
            for st in cur:
                t2=st%21; q=st//21; t1=q%21; f1=q//21
                f2=fuel_sum-used-f1
                val=dp[st]
                if f1>=d:
                    ns=enc(f1-d,d,max(0,t2-t1))
                    nv=val if val>t1 else t1
                    if ndp[ns]>nv:
                        if ndp[ns]==INF: nxt.append(ns)
                        ndp[ns]=nv
                if f2>=d:
                    ns=enc(f1,max(0,t1-t2),d)
                    nv=val if val>t2 else t2
                    if ndp[ns]>nv:
                        if ndp[ns]==INF: nxt.append(ns)
                        ndp[ns]=nv
            if not nxt:
                break
            # reset only touched states
            for st in cur: dp[st]=INF
            for st in nxt:
                dp[st]=ndp[st]; ndp[st]=INF
            cur=nxt
            used+=d
        return min(dp[st] for st in cur)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 11 行：`for d in demand:` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 4 行 `return -1`；第 7 行 `def enc(f1,t1,t2): return (f1*21+t1)*21+t2` |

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
    A["读题：最小化最大可能等待时间"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

