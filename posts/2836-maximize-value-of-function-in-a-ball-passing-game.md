---
title: "2836. 在传球游戏中最大化函数值"
problem_id: "2836"
slug: "maximize-value-of-function-in-a-ball-passing-game"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "数组", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximize-value-of-function-in-a-ball-passing-game/"
generated: "2026-12-05"
---

# 2836. 在传球游戏中最大化函数值

> **难度**：困难　**主题**：位运算 · 数组 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximize-value-of-function-in-a-ball-passing-game/)

## 一、题意与约束

给你一个长度为 `n` 下标从 <strong>0</strong> 开始的整数数组 `receiver` 和一个整数 `k` 。

总共有 `n` 名玩家，玩家 <strong>编号</strong> 互不相同，且为 `[0, n - 1]` 中的整数。这些玩家玩一个传球游戏，`receiver[i]` 表示编号为 `i` 的玩家会传球给编号为 `receiver[i]` 的玩家。玩家可以传球给自己，也就是说 `receiver[i]` 可能等于 `i` 。

你需要从 `n` 名玩家中选择一名玩家作为游戏开始时唯一手中有球的玩家，球会被传 <strong>恰好</strong> `k` 次。

如果选择编号为 `x` 的玩家作为开始玩家，定义函数 `f(x)` 表示从编号为 `x` 的玩家开始，`k` 次传球内所有接触过球玩家的编号之 <strong>和</strong> ，如果有玩家多次触球，则 <strong>累加多次</strong> 。换句话说， `f(x) = x + receiver[x] + receiver[receiver[x]] + ... + receiver<sup>(k)</sup>[x]` 。

你的任务时选择开始玩家 `x` ，目的是<strong>最大化</strong> `f(x)` 。

请你返回函数的 <strong>最大值</strong> 。

<strong>注意：</strong>`receiver` 可能含有重复元素。

<strong>示例 1：</strong>

| 传递次数 | 传球者编号 | 接球者编号 | x + 所有接球者编号 |
| --- | --- | --- | --- |
| | | | 2 |
| 1 | 2 | 1 | 3 |
| 2 | 1 | 0 | 3 |
| 3 | 0 | 2 | 5 |
| 4 | 2 | 1 | 6 |

```
输入：receiver = [2,0,1], k = 4
输出：6
解释：上表展示了从编号为 x = 2 开始的游戏过程。
从表中可知，f(2) 等于 6 。
6 是能得到最大的函数值。
所以输出为 6 。
```

<strong>示例 2：</strong>

| 传递次数 | 传球者编号 | 接球者编号 | x + 所有接球者编号 |
| --- | --- | --- | --- |
| | | | 4 |
| 1 | 4 | 3 | 7 |
| 2 | 3 | 2 | 9 |
| 3 | 2 | 1 | 10 |

```
输入：receiver = [1,1,1,2,3], k = 3
输出：10
解释：上表展示了从编号为 x = 4 开始的游戏过程。
从表中可知，f(4) 等于 10 。
10 是能得到最大的函数值。
所以输出为 10 。
```

<strong>提示：</strong>

- `1 <= receiver.length == n <= 10⁵`

- `0 <= receiver[i] <= n - 1`

- `1 <= k <= 10¹⁰`

## 二、思考过程

先抓住题目的对象与目标：**在传球游戏中最大化函数值**。它被标记为「位运算、数组、动态规划」，难度为「困难」。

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
    def getMaxFunctionValue(self, receiver: List[int], k: int) -> int:
        n = len(receiver)
        LOG = max(1, k.bit_length())
        up = [receiver]
        sm = [[i + receiver[i] for i in range(n)]]
        for b in range(1, LOG):
            pu = up[-1]
            ps = sm[-1]
            nu = [0] * n
            ns = [0] * n
            for i in range(n):
                m = pu[i]
                nu[i] = pu[m]
                ns[i] = ps[i] + ps[m] - m
            up.append(nu)
            sm.append(ns)
        best = 0
        for start in range(n):
            cur = start
            total = start
            kk = k
            b = 0
            while kk:
                if kk & 1:
                    total += sm[b][cur] - cur
                    cur = up[b][cur]
                kk >>= 1
                b += 1
            if total > best:
                best = total
        return best

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 7 行：`sm = [[i + receiver[i] for i in range(n)]]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 33 行 `return best` |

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
    A["读题：在传球游戏中最大化函数值"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

