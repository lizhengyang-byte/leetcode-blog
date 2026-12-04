---
title: "2721. 并行执行异步函数"
problem_id: "2721"
slug: "execute-asynchronous-functions-in-parallel"
difficulty: "中等"
category: "综合算法"
tags: []
language: "JavaScript"
source: "https://leetcode.cn/problems/execute-asynchronous-functions-in-parallel/"
generated: "2026-12-04"
---

# 2721. 并行执行异步函数

> **难度**：中等　**主题**：算法　**代码**：JavaScript　[原题链接](https://leetcode.cn/problems/execute-asynchronous-functions-in-parallel/)

## 一、题意与约束

给定一个异步函数数组 `functions`，返回一个新的 promise 对象 `promise`。数组中的每个函数都不接受参数并返回一个 promise。所有的 promise 都应该并行执行。

`promise` resolve 条件：

- 当所有从 `functions` 返回的 promise 都成功的并行解析时。`promise` 的解析值应该是一个按照它们在 `functions` 中的顺序排列的 promise 的解析值数组。`promise` 应该在数组中的所有异步函数并行执行完成时解析。

`promise` reject 条件：

- 当任何从 `functions` 返回的 promise 被拒绝时。`promise` 也会被拒绝，并返回第一个拒绝的原因。

请在不使用内置的 `Promise.all` 函数的情况下解决。

<strong>示例 1：</strong>

```
输入：functions = [
 () => new Promise(resolve => setTimeout(() => resolve(5), 200))
]
输出：{"t": 200, "resolved": [5]}
解释：
promiseAll(functions).then(console.log); // [5]

单个函数在 200 毫秒后以值 5 成功解析。
```

<strong>示例 2：</strong>

```
输入：functions = [
 () => new Promise(resolve => setTimeout(() => resolve(1), 200)), 
 () => new Promise((resolve, reject) => setTimeout(() => reject("Error"), 100))
]
输出：{"t": 100, "rejected": "Error"}
解释：由于其中一个 promise 被拒绝，返回的 promise 也在同一时间被拒绝并返回相同的错误。
```

<strong>示例 3：</strong>

```
输入：functions = [
 () => new Promise(resolve => setTimeout(() => resolve(4), 50)), 
 () => new Promise(resolve => setTimeout(() => resolve(10), 150)), 
 () => new Promise(resolve => setTimeout(() => resolve(16), 100))
]
输出：{"t": 150, "resolved": [4, 10, 16]}
解释：所有的 promise 都成功执行。当最后一个 promise 被解析时，返回的 promise 也被解析了。
```

<strong>提示：</strong>

- 函数 `functions` 是一个返回 promise 的函数数组

- `1 <= functions.length <= 10`

## 二、思考过程

先抓住题目的对象与目标：**并行执行异步函数**。它被标记为「基础算法」，难度为「中等」。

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
var promiseAll = function(functions) {
    return new Promise((resolve, reject) => {
        const n = functions.length;
        if (n === 0) return resolve([]);
        const res = new Array(n);
        let done = 0;
        functions.forEach((fn, i) => {
            try {
                Promise.resolve(fn()).then(v => {
                    res[i] = v;
                    if (++done === n) resolve(res);
                }, reject);
            } catch (e) {
                reject(e);
            }
        });
    });
};
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 2 行 `return new Promise((resolve, reject) => {`；第 4 行 `if (n === 0) return resolve([]);` |

代码的骨架是“维护 综合算法 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。

## 八、复杂度分析

- **时间**：O(1) / O(n)，依输入规模而定
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 输入为空
- 答案不存在
- 极端数据规模

## 十、算法地图

```mermaid
flowchart LR
    A["读题：并行执行异步函数"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

