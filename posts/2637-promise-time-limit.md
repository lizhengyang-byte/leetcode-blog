---
title: "2637. 有时间限制的 Promise 对象"
problem_id: "2637"
slug: "promise-time-limit"
difficulty: "中等"
category: "综合算法"
tags: []
language: "JavaScript"
source: "https://leetcode.cn/problems/promise-time-limit/"
generated: "2026-12-05"
---

# 2637. 有时间限制的 Promise 对象

> **难度**：中等　**主题**：算法　**代码**：JavaScript　[原题链接](https://leetcode.cn/problems/promise-time-limit/)

## 一、题意与约束

请你编写一个函数，它接受一个异步函数 `fn` 和一个以毫秒为单位的时间 `t`。它应根据限时函数返回一个有 <strong>限时</strong> 效果的函数。函数 `fn` 接受提供给 <strong>限时</strong> 函数的参数。

<strong>限时</strong> 函数应遵循以下规则：

- 如果 `fn` 在 `t` 毫秒的时间限制内完成，<strong>限时</strong> 函数应返回结果。

- 如果 `fn` 的执行超过时间限制，<strong>限时</strong>函数应拒绝并返回字符串 `"Time Limit Exceeded"` 。

<strong>示例 1：</strong>

```
输入：
fn = async (n) => { 
 await new Promise(res => setTimeout(res, 100)); 
 return n * n; 
}
inputs = [5]
t = 50
输出：{"rejected":"Time Limit Exceeded","time":50}
解释：
const limited = timeLimit(fn, t)
const start = performance.now()
let result;
try {
 const res = await limited(...inputs)
 result = {"resolved": res, "time": Math.floor(performance.now() - start)};
} catch (err) {
 result = {"rejected": err, "time": Math.floor(performance.now() - start)};
}
console.log(result) // 输出结果

提供的函数设置在 100ms 后执行完成，但是设置的超时时间为 50ms，所以在 t=50ms 时拒绝因为达到了超时时间。
```

<strong>示例 2：</strong>

```
输入：
fn = async (n) => { 
 await new Promise(res => setTimeout(res, 100)); 
 return n * n; 
}
inputs = [5]
t = 150
输出：{"resolved":25,"time":100}
解释：
在 t=100ms 时执行 5*5=25 ，没有达到超时时间。
```

<strong>示例 3：</strong>

```
输入：
fn = async (a, b) => { 
 await new Promise(res => setTimeout(res, 120)); 
 return a + b; 
}
inputs = [5,10]
t = 150
输出：{"resolved":15,"time":120}
解释：
在 t=120ms 时执行 5+10=15，没有达到超时时间。
```

<strong>示例 4：</strong>

```
输入：
fn = async () => { 
 throw "Error";
}
inputs = []
t = 1000
输出：{"rejected":"Error","time":0}
解释：
此函数始终丢出 Error
```

<strong>提示：</strong>

- `0 <= inputs.length <= 10`

- `0 <= t <= 1000`

- `fn` 返回一个 Promise 对象

## 二、思考过程

先抓住题目的对象与目标：**有时间限制的 Promise 对象**。它被标记为「基础算法」，难度为「中等」。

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
var timeLimit = function(fn, t) {
    return async function(...args) {
        return new Promise((resolve, reject) => {
            let finished = false;
            const timer = setTimeout(() => {
                if (!finished) {
                    finished = true;
                    reject("Time Limit Exceeded");
                }
            }, t);
            let p;
            try {
                p = Promise.resolve(fn(...args));
            } catch (e) {
                if (!finished) {
                    finished = true;
                    clearTimeout(timer);
                    reject(e);
                }
                return;
            }
            p.then(v => {
                if (!finished) {
                    finished = true;
                    clearTimeout(timer);
                    resolve(v);
                }
            }, e => {
                if (!finished) {
                    finished = true;
                    clearTimeout(timer);
                    reject(e);
                }
            });
        });
    };
};
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 2 行 `return async function(...args) {`；第 3 行 `return new Promise((resolve, reject) => {` |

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
    A["读题：有时间限制的 Promise 对象"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

