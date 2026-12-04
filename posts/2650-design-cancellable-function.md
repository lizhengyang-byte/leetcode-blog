---
title: "2650. 设计可取消函数"
problem_id: "2650"
slug: "design-cancellable-function"
difficulty: "困难"
category: "综合算法"
tags: []
language: "JavaScript"
source: "https://leetcode.cn/problems/design-cancellable-function/"
generated: "2026-12-04"
---

# 2650. 设计可取消函数

> **难度**：困难　**主题**：算法　**代码**：JavaScript　[原题链接](https://leetcode.cn/problems/design-cancellable-function/)

## 一、题意与约束

有时候你会有一个长时间运行的任务，并且你可能希望在它完成之前取消它。为了实现这个目标，请你编写一个名为 `cancellable` 的函数，它接收一个生成器对象，并返回一个包含两个值的数组：一个 <strong>取消函数</strong> 和一个 <strong>promise</strong> 对象。

你可以假设生成器函数只会生成 promise 对象。你的函数负责将 promise 对象解析的值传回生成器。如果 promise 被拒绝，你的函数应将该错误抛回给生成器。

如果在生成器完成之前调用了取消回调函数，则你的函数应该将错误抛回给生成器。该错误应该是字符串 `"Cancelled"`（而不是一个 `Error` 对象）。如果错误被捕获，则返回的 promise 应该解析为下一个生成或返回的值。否则，promise 应该被拒绝并抛出该错误。不应执行任何其他代码。

当生成器完成时，您的函数返回的 promise 应该解析为生成器返回的值。但是，如果生成器抛出错误，则返回的 promise 应该拒绝并抛出该错误。

下面的示例展示了你的代码会如何被使用：

```
function* tasks() {
 const val = yield new Promise(resolve => resolve(2 + 2));
 yield new Promise(resolve => setTimeout(resolve, 100));
 return val + 1; // calculation shouldn't be done.
}
const [cancel, promise] = cancellable(tasks());
setTimeout(cancel, 50);
promise.catch(console.log); // logs "Cancelled" at t=50ms
```

相反，如果 `cancel()` 没有被调用或者在 `t=100ms` 之后才被调用，那么 promise 应被解析为 `5` 。

<strong>示例 1：</strong>

```
输入：
generatorFunction = function*() { 
 return 42; 
}
cancelledAt = 100
输出：{"resolved": 42}
解释：
const generator = generatorFunction();
const [cancel, promise] = cancellable(generator);
setTimeout(cancel, 100);
promise.then(console.log); // 在 t=0ms 解析为 42

该生成器立即生成 42 并完成。因此，返回的 promise 立即解析为 42。请注意，取消已经完成的生成器没有任何作用。
```

<strong>示例 2：</strong>

```
输入：
generatorFunction = function*() { 
 const msg = yield new Promise(res => res("Hello")); 
 throw `Error: ${msg}`; 
}
cancelledAt = null
输出：{"rejected": "Error: Hello"}
解释：
一个 Promise 被生成。该函数通过等待 promise 解析并将解析后的值传回生成器来处理它。然后抛出一个错误，这会导致 promise 被同样抛出的错误拒绝。
```

<strong>示例 3：</strong>

```
输入：
generatorFunction = function*() { 
 yield new Promise(res => setTimeout(res, 200)); 
 return "Success"; 
}
cancelledAt = 100
输出：{"rejected": "Cancelled"}
解释：
当函数等待被生成的 promise 解析时，cancel() 被调用。这会导致一个错误消息被发送回生成器。由于这个错误没有被捕获，返回的 promise 会因为这个错误而被拒绝。
```

<strong>示例 4：</strong>

```
输入：
generatorFunction = function*() { 
 let result = 0; 
 yield new Promise(res => setTimeout(res, 100));
 result += yield new Promise(res => res(1)); 
 yield new Promise(res => setTimeout(res, 100)); 
 result += yield new Promise(res => res(1)); 
 return result;
}
cancelledAt = null
输出：{"resolved": 2}
解释：
生成器生成了 4 个 promise 。其中两个 promise 的值被添加到结果中。200ms 后，生成器以值 2 完成，该值被返回的 promise 解析。
```

<strong>示例 5：</strong>

```
输入：
generatorFunction = function*() { 
 let result = 0; 
 try { 
 yield new Promise(res => setTimeout(res, 100)); 
 result += yield new Promise(res => res(1)); 
 yield new Promise(res => setTimeout(res, 100)); 
 result += yield new Promise(res => res(1)); 
 } catch(e) { 
 return result; 
 } 
 return result; 
}
cancelledAt = 150
输出：{"resolved": 1}
解释：
前两个生成的 promise 解析并导致结果递增。然而，在 t=150ms 时，生成器被取消了。发送给生成器的错误被捕获，结果被返回并最终由返回的 promise 解析。
```

<strong>示例 6：</strong>

```
输入：
generatorFunction = function*() { 
 try { 
 yield new Promise((resolve, reject) => reject("Promise Rejected")); 
 } catch(e) { 
 let a = yield new Promise(resolve => resolve(2));
 let b = yield new Promise(resolve => resolve(2)); 
 return a + b; 
 }; 
}
cancelledAt = null
输出：{"resolved": 4}
解释：
第一个生成的 promise 立即被拒绝。该错误被捕获。因为生成器没有被取消，执行继续像往常一样。最终解析为 2 + 2 = 4。
```

<strong>提示：</strong>

- `cancelledAt == null or 0 <= cancelledAt <= 1000`

- `generatorFunction` 返回一个生成器对象

## 二、思考过程

先抓住题目的对象与目标：**设计可取消函数**。它被标记为「基础算法」，难度为「困难」。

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
var cancellable = function(generator) {
    let cancelled = false;
    const cancel = () => { cancelled = true; };
    const promise = (async () => {
        let next = generator.next();
        while (!next.done) {
            let value;
            try {
                value = await next.value;
                if (cancelled) throw "Cancelled";
            } catch (e) {
                next = generator.throw(e);
                continue;
            }
            next = generator.next(value);
        }
        return next.value;
    })();
    return [cancel, promise];
};
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 6 行：`while (!next.done) {` |
| 分支 | 1 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 17 行 `return next.value;`；第 19 行 `return [cancel, promise];` |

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
    A["读题：设计可取消函数"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

