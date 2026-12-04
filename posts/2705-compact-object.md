---
title: "2705. 精简对象"
problem_id: "2705"
slug: "compact-object"
difficulty: "中等"
category: "综合算法"
tags: []
language: "JavaScript"
source: "https://leetcode.cn/problems/compact-object/"
generated: "2026-12-04"
---

# 2705. 精简对象

> **难度**：中等　**主题**：算法　**代码**：JavaScript　[原题链接](https://leetcode.cn/problems/compact-object/)

## 一、题意与约束

现给定一个对象或数组 `obj`，返回一个 <strong>精简对象</strong> 。

<strong>精简对象</strong> 与原始对象相同，只是将包含 <strong>假</strong> 值的键移除。该操作适用于对象及其嵌套对象。数组被视为索引作为键的对象。当 `Boolean(value)` 返回 `false` 时，值被视为 <strong>假</strong> 值。

你可以假设 `obj` 是 `JSON.parse` 的输出结果。换句话说，它是有效的 JSON。

<strong>示例 1：</strong>

```
输入：obj = [null, 0, false, 1]
输出：[1]
解释：数组中的所有假值已被移除。
```

<strong>示例 2：</strong>

```
输入：obj = {"a": null, "b": [false, 1]}
输出：{"b": [1]}
解释：obj["a"] 和 obj["b"][0] 包含假值，因此被移除。
```

<strong>示例 3：</strong>

```
输入：obj = [null, 0, 5, [0], [false, 16]]
输出：[5, [], [16]]
解释：obj[0], obj[1], obj[3][0], 和 obj[4][0] 包含假值，因此被移除。
```

<strong>提示：</strong>

- `obj` 是一个有效的 JSON 对象

- `2 <= JSON.stringify(obj).length <= 10⁶`

## 二、思考过程

先抓住题目的对象与目标：**精简对象**。它被标记为「基础算法」，难度为「中等」。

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

```javascript
var compactObject = function(obj) {
    if (Array.isArray(obj)) {
        const out = [];
        for (const x of obj) {
            if (x) out.push(compactObject(x));
        }
        return out;
    }
    if (obj !== null && typeof obj === 'object') {
        const out = {};
        for (const k of Object.keys(obj)) {
            if (obj[k]) out[k] = compactObject(obj[k]);
        }
        return out;
    }
    return obj;
};
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 4 行：`for (const x of obj) {` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 7 行 `return out;`；第 14 行 `return out;` |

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
    A["读题：精简对象"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

