---
title: "3200. 三角形的最大高度"
problem_id: "3200"
slug: "maximum-height-of-a-triangle"
difficulty: "简单"
category: "回溯与搜索"
tags: ["数组", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/maximum-height-of-a-triangle/"
generated: "2026-12-04"
---

# 3200. 三角形的最大高度

> **难度**：简单　**主题**：数组 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/maximum-height-of-a-triangle/)

## 一、题意与约束

给你两个整数 `red` 和 `blue`，分别表示红色球和蓝色球的数量。你需要使用这些球来组成一个三角形，满足第 1 行有 1 个球，第 2 行有 2 个球，第 3 行有 3 个球，依此类推。

每一行的球必须是 <strong>相同</strong>颜色，且相邻行的颜色必须<strong>不同</strong>。

返回可以实现的三角形的 <strong>最大</strong>高度。

<strong>示例 1：</strong>

<strong>输入：</strong> red = 2, blue = 4

<strong>输出：</strong> 3

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/16/brb.png)

上图显示了唯一可能的排列方式。

<strong>示例 2：</strong>

<strong>输入：</strong> red = 2, blue = 1

<strong>输出：</strong> 2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/16/br.png)

上图显示了唯一可能的排列方式。

<strong>示例 3：</strong>

<strong>输入：</strong> red = 1, blue = 1

<strong>输出：</strong> 1

<strong>示例 4：</strong>

<strong>输入：</strong> red = 10, blue = 1

<strong>输出：</strong> 2

<strong>解释：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2024/06/16/br.png)

上图显示了唯一可能的排列方式。

<strong>提示：</strong>

- `1 <= red, blue <= 100`

## 二、思考过程

先抓住题目的对象与目标：**三角形的最大高度**。它被标记为「数组、枚举」，难度为「简单」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
class Solution:
    def maxHeightOfTriangle(self, red, blue):
        def height(a, b):
            h = 0
            row = 1
            turn = 0
            while True:
                if turn == 0:
                    if a >= row: a -= row
                    else: break
                else:
                    if b >= row: b -= row
                    else: break
                h += 1; row += 1; turn ^= 1
            return h
        return max(height(red, blue), height(blue, red))

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 7 行：`while True:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 15 行 `return h`；第 16 行 `return max(height(red, blue), height(blue, red))` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：三角形的最大高度"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

