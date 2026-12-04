---
title: "2303. 计算应缴税款总额"
problem_id: "2303"
slug: "calculate-amount-paid-in-taxes"
difficulty: "简单"
category: "矩阵与网格"
tags: ["数组", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/calculate-amount-paid-in-taxes/"
generated: "2026-12-04"
---

# 2303. 计算应缴税款总额

> **难度**：简单　**主题**：数组 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/calculate-amount-paid-in-taxes/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的二维整数数组 `brackets` ，其中 `brackets[i] = [upper<sub>i</sub>, percent<sub>i</sub>]` ，表示第 `i` 个税级的上限是 `upper<sub>i</sub>` ，征收的税率为 `percent<sub>i</sub>` 。税级按上限 <strong>从低到高排序</strong>（在满足 `0 < i < brackets.length` 的前提下，`upper<sub>i-1</sub>< upper<sub>i</sub>`）。

税款计算方式如下：

- 不超过 `upper<sub>0</sub>` 的收入按税率 `percent<sub>0</sub>` 缴纳

- 接着 `upper<sub>1</sub>- upper<sub>0</sub>` 的部分按税率 `percent<sub>1</sub>` 缴纳

- 然后 `upper<sub>2</sub>- upper<sub>1</sub>` 的部分按税率 `percent<sub>2</sub>` 缴纳

- 以此类推

给你一个整数 `income` 表示你的总收入。返回你需要缴纳的税款总额。与标准答案误差不超 `10⁻⁵` 的结果将被视作正确答案。

<strong>示例 1：</strong>

```
输入：brackets = [[3,50],[7,10],[12,25]], income = 10
输出：2.65000
解释：
前 $3 的税率为 50% 。需要支付税款 $3 * 50% = $1.50 。
接下来 $7 - $3 = $4 的税率为 10% 。需要支付税款 $4 * 10% = $0.40 。
最后 $10 - $7 = $3 的税率为 25% 。需要支付税款 $3 * 25% = $0.75 。
需要支付的税款总计 $1.50 + $0.40 + $0.75 = $2.65 。
```

<strong>示例 2：</strong>

```
输入：brackets = [[1,0],[4,25],[5,50]], income = 2
输出：0.25000
解释：
前 $1 的税率为 0% 。需要支付税款 $1 * 0% = $0 。
剩下 $1 的税率为 25% 。需要支付税款 $1 * 25% = $0.25 。
需要支付的税款总计 $0 + $0.25 = $0.25 。
```

<strong>示例 3：</strong>

```
输入：brackets = [[2,50]], income = 0
输出：0.00000
解释：
没有收入，无需纳税，需要支付的税款总计 $0 。
```

<strong>提示：</strong>

- `1 <= brackets.length <= 100`

- `1 <= upper<sub>i</sub><= 1000`

- `0 <= percent<sub>i</sub><= 100`

- `0 <= income <= 1000`

- `upper<sub>i</sub>` 按递增顺序排列

- `upper<sub>i</sub>` 中的所有值 <strong>互不相同</strong>

- 最后一个税级的上限大于等于 `income`

## 二、思考过程

先抓住题目的对象与目标：**计算应缴税款总额**。它被标记为「数组、模拟」，难度为「简单」。

第一层思考：网格是隐式图：每个格子是顶点，上下左右是边。方向数组把邻居枚举标准化，访问标记防止重复。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **矩阵与网格**。形式化建模如下：

网格 $G$ 的顶点为 $(i,j)$，边连接四邻域：
$$(i,j)\sim(i\pm1,j),\quad(i,j)\sim(i,j\pm1).$$
对每个格子做常数次转移，总代价 $O(mn)$；方向数组把邻居枚举写成统一形式。

![矩阵与网格结构示意图](../assets/diagrams/matrix.svg)

*图：网格是隐式图，方向数组枚举四邻。*

## 四、算法设计

1. 定义方向数组
2. 遍历每个格子
3. 向合法邻居转移
4. 汇总目标格

## 五、代码实现

```python3
class Solution:
    def calculateTax(self, brackets, income):
        tax=0.0; prev=0
        for upper,rate in brackets:
            if income<=prev: break
            amt=min(income,upper)-prev
            tax+=amt*rate/100
            prev=upper
        return tax
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`for upper,rate in brackets:` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 9 行 `return tax` |

代码的骨架是“维护 矩阵与网格 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个格子只由邻居转移一次，访问标记保证不重复；按拓扑顺序（行优先或 BFS 层）递推不漏状态。

## 八、复杂度分析

- **时间**：O(mn)（每个格子常数次访问）
- **空间**：O(mn) 或 O(1)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 边界越界
- 起点/终点是否为障碍
- 重复访问

## 十、算法地图

```mermaid
flowchart LR
    A["读题：计算应缴税款总额"] --> B["抽象：矩阵与网格"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **矩阵与网格** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

