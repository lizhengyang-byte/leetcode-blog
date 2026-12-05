---
title: "2155. 分组得分最高的所有下标"
problem_id: "2155"
slug: "all-divisions-with-the-highest-score-of-a-binary-array"
difficulty: "中等"
category: "数组与序列"
tags: ["数组"]
language: "Python 3"
source: "https://leetcode.cn/problems/all-divisions-with-the-highest-score-of-a-binary-array/"
generated: "2026-12-05"
---

# 2155. 分组得分最高的所有下标

> **难度**：中等　**主题**：数组　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/all-divisions-with-the-highest-score-of-a-binary-array/)

## 一、题意与约束

给你一个下标从 <strong>0</strong> 开始的二进制数组 `nums` ，数组长度为 `n` 。`nums` 可以按下标 `i`（ `0 <= i <= n` ）拆分成两个数组（可能为空）：`nums<sub>left</sub>` 和 `nums<sub>right</sub>` 。

- `nums<sub>left</sub>` 包含 `nums` 中从下标 `0` 到 `i - 1` 的所有元素<strong>（包括</strong>`0`<strong>和</strong>`i - 1`<strong>）</strong>，而 `nums<sub>right</sub>` 包含 `nums` 中从下标 `i` 到 `n - 1` 的所有元素<strong>（包括</strong>`i`<strong>和</strong>`n - 1`<strong>）。</strong>

- 如果 `i == 0` ，`nums<sub>left</sub>` 为 <strong>空</strong> ，而 `nums<sub>right</sub>` 将包含 `nums` 中的所有元素。

- 如果 `i == n` ，`nums<sub>left</sub>` 将包含 `nums` 中的所有元素，而 `nums<sub>right</sub>` 为 <strong>空</strong> 。

下标 `i`<strong></strong>的<strong>分组得分</strong> 为 `nums<sub>left</sub>` 中 `0` 的个数和 `nums<sub>right</sub>` 中 `1` 的个数之<strong>和</strong> 。

返回 <strong>分组得分 最高</strong> 的 <strong>所有不同下标</strong> 。你可以按 <strong>任意顺序</strong> 返回答案。

<strong>示例 1：</strong>

```
输入：nums = [0,0,1,0]
输出：[2,4]
解释：按下标分组
- 0 ：numsleft 为 [] 。numsright 为 [0,0,1,0] 。得分为 0 + 1 = 1 。
- 1 ：numsleft 为 [0] 。numsright 为 [0,1,0] 。得分为 1 + 1 = 2 。
- 2 ：numsleft 为 [0,0] 。numsright 为 [1,0] 。得分为 2 + 1 = 3 。
- 3 ：numsleft 为 [0,0,1] 。numsright 为 [0] 。得分为 2 + 0 = 2 。
- 4 ：numsleft 为 [0,0,1,0] 。numsright 为 [] 。得分为 3 + 0 = 3 。
下标 2 和 4 都可以得到最高的分组得分 3 。
注意，答案 [4,2] 也被视为正确答案。
```

<strong>示例 2：</strong>

```
输入：nums = [0,0,0]
输出：[3]
解释：按下标分组
- 0 ：numsleft 为 [] 。numsright 为 [0,0,0] 。得分为 0 + 0 = 0 。
- 1 ：numsleft 为 [0] 。numsright 为 [0,0] 。得分为 1 + 0 = 1 。
- 2 ：numsleft 为 [0,0] 。numsright 为 [0] 。得分为 2 + 0 = 2 。
- 3 ：numsleft 为 [0,0,0] 。numsright 为 [] 。得分为 3 + 0 = 3 。
只有下标 3 可以得到最高的分组得分 3 。
```

<strong>示例 3：</strong>

```
输入：nums = [1,1]
输出：[0]
解释：按下标分组
- 0 ：numsleft 为 [] 。numsright 为 [1,1] 。得分为 0 + 2 = 2 。
- 1 ：numsleft 为 [1] 。numsright 为 [1] 。得分为 0 + 1 = 1 。
- 2 ：numsleft 为 [1,1] 。numsright 为 [] 。得分为 0 + 0 = 0 。
只有下标 0 可以得到最高的分组得分 2 。
```

<strong>提示：</strong>

- `n == nums.length`

- `1 <= n <= 10⁵`

- `nums[i]` 为 `0` 或 `1`

## 二、思考过程

先抓住题目的对象与目标：**分组得分最高的所有下标**。它被标记为「数组」，难度为「中等」。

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
    def maxScoreIndices(self, nums):
        n=len(nums); tot=sum(nums)
        best=-1; ones=0; res=[]
        for i in range(n+1):
            z=i-ones; sc=z+(tot-ones)
            if sc>best: best=sc; res=[i]
            elif sc==best: res.append(i)
            if i<n: ones+=nums[i]
        return res
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 5 行：`for i in range(n+1):` |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 10 行 `return res` |

代码的骨架是“维护 数组与序列 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。

## 八、复杂度分析

- **时间**：O(n)（线性扫描）
- **空间**：O(1) 或 O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空数组
- 单元素
- 下标越界与负数下标

## 十、算法地图

```mermaid
flowchart LR
    A["读题：分组得分最高的所有下标"] --> B["抽象：数组与序列"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **数组与序列** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

