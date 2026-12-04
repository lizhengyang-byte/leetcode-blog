---
title: "3273. 对 Bob 造成的最少伤害"
problem_id: "3273"
slug: "minimum-amount-of-damage-dealt-to-bob"
difficulty: "困难"
category: "排序与选择"
tags: ["贪心", "数组", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-amount-of-damage-dealt-to-bob/"
generated: "2026-12-04"
---

# 3273. 对 Bob 造成的最少伤害

> **难度**：困难　**主题**：贪心 · 数组 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-amount-of-damage-dealt-to-bob/)

## 一、题意与约束

给你一个整数 `power` 和两个整数数组 `damage` 和 `health` ，两个数组的长度都为 `n` 。

Bob 有 `n` 个敌人，如果第 `i` 个敌人还活着（也就是健康值 `health[i] > 0` 的时候），每秒钟会对 Bob 造成 `damage[i]` <strong>点</strong> 伤害。

每一秒中，在敌人对 Bob 造成伤害 <strong>之后</strong> ，Bob 会选择 <strong>一个</strong> 还活着的敌人进行攻击，该敌人的健康值减少 `power` 。

请你返回 Bob 将 <strong>所有</strong> `n` 个敌人都消灭之前，<strong>最少</strong> 会受到多少伤害。

<strong>示例 1：</strong>

<strong>输入：</strong>power = 4, damage = [1,2,3,4], health = [4,5,6,8]

<strong>输出：</strong>39

<strong>解释：</strong>

- 最开始 2 秒内都攻击敌人 3 ，然后敌人 3 会被消灭，这段时间内对 Bob 的总伤害是 `10 + 10 = 20` 点。

- 接下来 2 秒内都攻击敌人 2 ，然后敌人 2 会被消灭，这段时间内对 Bob 的总伤害是 `6 + 6 = 12` 点。

- 接下来 1 秒内都攻击敌人 0 ，然后敌人 0 会被消灭，这段时间内对 Bob 的总伤害是 `3` 点。

- 接下来 2 秒内都攻击敌人 1 ，然后敌人 1 会被消灭，这段时间内对 Bob 的总伤害是 `2 + 2 = 4` 点。

<strong>示例 2：</strong>

<strong>输入：</strong>power = 1, damage = [1,1,1,1], health = [1,2,3,4]

<strong>输出：</strong>20

<strong>解释：</strong>

- 最开始 1 秒内都攻击敌人 0 ，然后敌人 0 会被消灭，这段时间对 Bob 的总伤害是 `4` 点。

- 接下来 2 秒内都攻击敌人 1 ，然后敌人 1 会被消灭，这段时间对 Bob 的总伤害是 `3 + 3 = 6` 点。

- 接下来 3 秒内都攻击敌人 2 ，然后敌人 2 会被消灭，这段时间对 Bob 的总伤害是 `2 + 2 + 2 = 6` 点。

- 接下来 4 秒内都攻击敌人 3 ，然后敌人 3 会被消灭，这段时间对 Bob 的总伤害是 `1 + 1 + 1 + 1 = 4` 点。

<strong>示例 3：</strong>

<strong>输入：</strong>power = 8, damage = [40], health = [59]

<strong>输出：</strong>320

<strong>提示：</strong>

- `1 <= power <= 10⁴`

- `1 <= n == damage.length == health.length <= 10⁵`

- `1 <= damage[i], health[i] <= 10⁴`

## 二、思考过程

先抓住题目的对象与目标：**对 Bob 造成的最少伤害**。它被标记为「贪心、数组、排序」，难度为「困难」。

第一层思考：排序把无序集合变成可利用的单调结构；很多“第 k 小/相邻差/区间合并”问题在排序后只需一次线性扫描。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **排序与选择**。形式化建模如下：

排序建立全序关系 $\preceq$，使任意相邻元素满足 $a_i\preceq a_{i+1}$。比较排序的决策树下界为
$$T(n)\ge \log_2(n!)=\Theta(n\log n).$$
排序后，第 $k$ 小、相邻差与区间合并都可在线性扫描中解决。

![排序与选择结构示意图](../assets/diagrams/sort.svg)

*图：排序把无序集合变成单调序列。*

## 四、算法设计

1. 确定排序键
2. 排序或维护前 k
3. 线性扫描统计
4. 输出结果

## 五、代码实现

```python3

class Solution:
    def minDamage(self, power: int, damage: List[int], health: List[int]) -> int:
        from functools import cmp_to_key
        n = len(damage)
        turns = [(health[i] + power - 1) // power for i in range(n)]
        def cmp(a, b):
            # a: (turns, damage, idx)  sort t/d ascending -> t_a*d_b vs t_b*d_a
            x = a[0] * b[1]
            y = b[0] * a[1]
            if x < y:
                return -1
            if x > y:
                return 1
            return 0
        items = sorted([(turns[i], damage[i]) for i in range(n)], key=cmp_to_key(cmp))
        total = 0
        time = 0
        for t, d in items:
            time += t
            total += d * time
        return total

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 6 行：`turns = [(health[i] + power - 1) // power for i in range(n)]` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 12 行 `return -1`；第 14 行 `return 1` |

代码的骨架是“维护 排序与选择 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

比较排序的每次交换消除一个逆序；排序后全序成立。基于比较的决策树下界由 $n!$ 种可能排列推出。

## 八、复杂度分析

- **时间**：O(n log n)（比较排序）或 O(n + k)（计数排序）
- **空间**：O(n) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 比较器是否满足全序
- 相同键的稳定性
- 第 k 小从 0 还是 1 开始

## 十、算法地图

```mermaid
flowchart LR
    A["读题：对 Bob 造成的最少伤害"] --> B["抽象：排序与选择"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **排序与选择** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **排序与选择** 的迁移训练。深读要区分比较模型与非比较模型。基于比较的排序下界是 $\Omega(n\log n)$；计数/基数排序利用值域突破这个下界。若只需第 k 小，快速选择期望 $O(n)$，但最坏需要中位数取枢轴或改用堆。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
