---
title: "2693. 使用自定义上下文调用函数"
problem_id: "2693"
slug: "call-function-with-custom-context"
difficulty: "中等"
category: "综合算法"
tags: []
language: "JavaScript"
source: "https://leetcode.cn/problems/call-function-with-custom-context/"
generated: "2026-12-04"
---

# 2693. 使用自定义上下文调用函数

> **难度**：中等　**主题**：算法　**代码**：JavaScript　[原题链接](https://leetcode.cn/problems/call-function-with-custom-context/)

## 一、题意与约束

增强所有函数，使其具有 `callPolyfill` 方法。该方法接受一个对象 `obj` 作为第一个参数，以及任意数量的附加参数。`obj` 成为函数的 `this` 上下文。附加参数将传递给该函数（即 `callPolyfill` 方法所属的函数）。

例如，如果有以下函数：

```
function tax(price, taxRate) {
 const totalCost = price * (1 + taxRate);
 console.log(`The cost of ${this.item} is ${totalCost}`);
}
```

调用 `tax(10, 0.1)` 将输出 `"The cost of undefined is 11"` 。这是因为 `this` 上下文未定义。

然而，调用 `tax.callPolyfill({item: "salad"}, 10, 0.1)` 将输出 `"The cost of salad is 11"` 。`this` 上下文被正确设置，函数输出了适当的结果。

请在不使用内置的 `Function.call` 方法的情况下解决这个问题。

<strong>示例 1：</strong>

```
输入：
fn = function add(b) {
 return this.a + b;
}
args = [{"a": 5}, 7]
输出：12
解释：
fn.callPolyfill({"a": 5}, 7); // 12
callPolyfill 将 "this" 上下文设置为 {"a": 5} ，并将 7 作为参数传递。
```

<strong>示例 2：</strong>

```
输入：
fn = function tax(price, taxRate) { 
 return `The cost of the ${this.item} is ${price * taxRate}`; 
}
args = [{"item": "burger"}, 10, 1,1]
输出："The cost of the burger is 11"
解释：callPolyfill 将 "this" 上下文设置为 {"item": "burger"} ，并将 10 和 1.1 作为附加参数传递。
```

<strong>提示：</strong>

- `typeof args[0] == 'object' and args[0] != null`

- `1 <= args.length <= 100`

- `2 <= JSON.stringify(args[0]).length <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**使用自定义上下文调用函数**。它被标记为「基础算法」，难度为「中等」。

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
Function.prototype.callPolyfill = function(context, ...args) {
    const key = Symbol();
    Object.defineProperty(context, key, {value: this, configurable: true});
    try {
        return context[key](...args);
    } finally {
        delete context[key];
    }
};
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 5 行 `return context[key](...args);` |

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
    A["读题：使用自定义上下文调用函数"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

