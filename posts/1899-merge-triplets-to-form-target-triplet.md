---
title: "1899. 合并若干三元组以形成目标三元组"
problem_id: "1899"
slug: "merge-triplets-to-form-target-triplet"
difficulty: "中等"
category: "数组与序列"
tags: ["贪心", "数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/merge-triplets-to-form-target-triplet/"
generated: "2026-12-04"
---

# 1899. 合并若干三元组以形成目标三元组

> **难度**：中等　**主题**：贪心 · 数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/merge-triplets-to-form-target-triplet/)

## 一、题意与约束

<strong>三元组</strong> 是一个由三个整数组成的数组。给你一个二维整数数组 `triplets` ，其中 `triplets[i] = [a<sub>i</sub>, b<sub>i</sub>, c<sub>i</sub>]` 表示第 `i` 个 <strong>三元组</strong> 。同时，给你一个整数数组 `target = [x, y, z]` ，表示你想要得到的 <strong>三元组</strong> 。

为了得到 `target` ，你需要对 `triplets` 执行下面的操作 <strong>任意次</strong>（可能 <strong>零</strong> 次）：

- 选出两个下标（下标 <strong>从 0 开始</strong> 计数）`i` 和 `j`（`i != j`），并 <strong>更新</strong> `triplets[j]` 为 `[max(a<sub>i</sub>, a<sub>j</sub>), max(b<sub>i</sub>, b<sub>j</sub>), max(c<sub>i</sub>, c<sub>j</sub>)]` 。

- 例如，`triplets[i] = [2, 5, 3]` 且 `triplets[j] = [1, 7, 5]`，`triplets[j]` 将会更新为 `[max(2, 1), max(5, 7), max(3, 5)] = [2, 7, 5]` 。

如果通过以上操作我们可以使得目标 <strong>三元组</strong> `target` 成为 `triplets` 的一个 <strong>元素</strong> ，则返回 `true` ；否则，返回 `false` 。

<strong>示例 1：</strong>

```
输入：triplets = [[2,5,3],[1,8,4],[1,7,5]], target = [2,7,5]
输出：true
解释：执行下述操作：
- 选择第一个和最后一个三元组 [[2,5,3],[1,8,4],[1,7,5]] 。更新最后一个三元组为 [max(2,1), max(5,7), max(3,5)] = [2,7,5] 。triplets = [[2,5,3],[1,8,4],[2,7,5]]
目标三元组 [2,7,5] 现在是 triplets 的一个元素。
```

<strong>示例 2：</strong>

```
输入：triplets = [[1,3,4],[2,5,8]], target = [2,5,8]
输出：true
解释：目标三元组 [2,5,8] 已经是 triplets 的一个元素。
```

<strong>示例 3：</strong>

```
输入：triplets = [[2,5,3],[2,3,4],[1,2,5],[5,2,3]], target = [5,5,5]
输出：true
解释：执行下述操作：
- 选择第一个和第三个三元组 [[2,5,3],[2,3,4],[1,2,5],[5,2,3]] 。更新第三个三元组为 [max(2,1), max(5,2), max(3,5)] = [2,5,5] 。triplets = [[2,5,3],[2,3,4],[2,5,5],[5,2,3]] 。
- 选择第三个和第四个三元组 [[2,5,3],[2,3,4],[2,5,5],[5,2,3]] 。更新第四个三元组为 [max(2,5), max(5,2), max(5,3)] = [5,5,5] 。triplets = [[2,5,3],[2,3,4],[2,5,5],[5,5,5]] 。
目标三元组 [5,5,5] 现在是 triplets 的一个元素。
```

<strong>示例 4：</strong>

```
输入：triplets = [[3,4,5],[4,5,6]], target = [3,2,5]
输出：false
解释：无法得到 [3,2,5] ，因为 triplets 不含 2 。
```

<strong>提示：</strong>

- `1 <= triplets.length <= 10⁵`

- `triplets[i].length == target.length == 3`

- `1 <= a<sub>i</sub>, b<sub>i</sub>, c<sub>i</sub>, x, y, z <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**合并若干三元组以形成目标三元组**。它被标记为「贪心、数组」，难度为「中等」。

第一层思考：数组问题的第一抓手是下标与区间。先明确要维护的是前缀、后缀、窗口还是差分，再决定扫描方向。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **数组与序列**。形式化建模如下：

数组 $a_0,\ldots,a_{n-1}$ 的前缀和定义为
$$S_i=\sum_{j<i}a_j,\qquad \sum_{j=l}^{r-1}a_j=S_r-S_l.$$
差分是其逆运算：区间加 $x$ 只需修改 $d_l+=x,\ d_r-=x$，最后前缀还原。

![数组与序列结构示意图](../assets/diagrams/array.svg)

*图：前缀和：区间和化为两个前缀之差。*

## 四、算法设计

1. 确定扫描方向
2. 维护前缀/差分/窗口
3. 逐元素更新
4. 输出区间结果

## 五、代码实现

```python3
class Solution:
    def mergeTriplets(self, triplets, target):
        got=[False]*3
        for t in triplets:
            if all(t[i]<=target[i] for i in range(3)):
                for i in range(3):
                    if t[i]==target[i]: got[i]=True
        return all(got)
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 4 行：`for t in triplets:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 8 行 `return all(got)` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(n²) 或更高（存在嵌套扫描）
- **空间**：O(n) 或 O(n²)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：合并若干三元组以形成目标三元组"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

