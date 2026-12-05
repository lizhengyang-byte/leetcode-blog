---
title: "LCR 148. 验证图书取出顺序"
problem_id: "LCR 148"
slug: "zhan-de-ya-ru-dan-chu-xu-lie-lcof"
difficulty: "中等"
category: "堆与有序集合"
tags: ["栈", "数组", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/zhan-de-ya-ru-dan-chu-xu-lie-lcof/"
generated: "2026-12-05"
---

# LCR 148. 验证图书取出顺序

> **难度**：中等　**主题**：栈 · 数组 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/zhan-de-ya-ru-dan-chu-xu-lie-lcof/)

## 一、题意与约束

现在图书馆有一堆图书需要放入书架，并且图书馆的书架是一种特殊的数据结构，只能按照 <strong>一定</strong> 的顺序 <strong>放入</strong> 和 <strong>拿取</strong> 书籍。

给定一个表示图书放入顺序的整数序列 `putIn`，请判断序列 `takeOut` 是否为按照正确的顺序拿取书籍的操作序列。你可以假设放入书架的所有书籍编号都不相同。

<strong>示例 1：</strong>

```
输入：putIn = [6,7,8,9,10,11], takeOut = [9,11,10,8,7,6]
输出：true
解释：我们可以按以下操作放入并拿取书籍：
push(6), push(7), push(8), push(9), pop() -> 9,
push(10), push(11),pop() -> 11,pop() -> 10, pop() -> 8, pop() -> 7, pop() -> 6
```

<strong>示例 2：</strong>

```
输入：putIn = [6,7,8,9,10,11], takeOut = [11,9,8,10,6,7]
输出：false
解释：6 不能在 7 之前取出。
```

<strong>提示：</strong>

- `0 <= putIn.length == takeOut.length <= 1000`

- `0 <= putIn[i], takeOut < 1000`

- `putIn` 是 `takeOut` 的排列。

注意：本题与主站 946 题相同：[https://leetcode.cn/problems/validate-stack-sequences/](https://leetcode.cn/problems/validate-stack-sequences/)

## 二、思考过程

先抓住题目的对象与目标：**验证图书取出顺序**。它被标记为「栈、数组、模拟」，难度为「中等」。

第一层思考：每次只需要当前最小/最大候选，而不需要完整排序。堆用局部有序性换取更低的维护成本；有序集合则支持排名与前后驱查询。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **堆与有序集合**。形式化建模如下：

堆维护偏序：父节点不大于（或不小于）子节点。插入与删除堆顶的代价为 $O(\log n)$，取极值为 $O(1)$。若只需前 $k$ 个候选，保留大小为 $k$ 的堆即可把空间压到 $O(k)$。

![堆与有序集合结构示意图](../assets/diagrams/heap.svg)

*图：局部堆序：堆顶始终是当前最优候选。*

## 四、算法设计

1. 选择极值方向
2. 维护容量或堆序
3. 弹出无效候选
4. 取堆顶作为答案

## 五、代码实现

```python3
class Solution:
    def validateBookSequences(self, putIn: List[int], takeOut: List[int]) -> bool:
        stack = []
        i = 0
        for x in putIn:
            stack.append(x)
            while stack and stack[-1] == takeOut[i]:
                stack.pop()
                i += 1
        return i == len(takeOut)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for x in putIn:` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 10 行 `return i == len(takeOut)` |

代码的骨架是“维护 堆与有序集合 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

堆序保证堆顶是当前极值；每次弹出后下沉恢复堆序，因此连续取出的序列单调。

## 八、复杂度分析

- **时间**：O(n log n)（堆操作）或 O(n log k)
- **空间**：O(n) 或 O(k)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 堆顶为空
- 相同优先级元素的稳定性
- 容量 k 大于元素数

## 十、算法地图

```mermaid
flowchart LR
    A["读题：验证图书取出顺序"] --> B["抽象：堆与有序集合"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **堆与有序集合** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

