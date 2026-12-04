---
title: "3886. 可排序整数求和"
problem_id: "3886"
slug: "sum-of-sortable-integers"
difficulty: "困难"
category: "回溯与搜索"
tags: ["数组", "数学", "枚举", "排序"]
language: "Python 3"
source: "https://leetcode.cn/problems/sum-of-sortable-integers/"
generated: "2026-12-04"
---

# 3886. 可排序整数求和

> **难度**：困难　**主题**：数组 · 数学 · 枚举 · 排序　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/sum-of-sortable-integers/)

## 一、题意与约束

给你一个长度为 `n` 的整数数组 `nums`。

如果一个整数 `k` 满足以下条件，则称其为 <strong>可排序整数</strong>：`k` 是 `n` 的 <strong>因数</strong>，且可以通过依次执行以下操作将 `nums` 排序为<strong>非递减顺序</strong>：

- 将 `nums` 划分为长度为 `k` 的<strong>连续子数组</strong>。

- <strong>独立地对每个子数组进行循环移动</strong>（左移或右移任意次数）。

返回所有可能的可排序整数 `k` 的和。

<strong>子数组</strong> 是数组中的一个连续、非空元素序列。

<strong>示例 1：</strong>

<strong>输入：</strong> nums = [3,1,2]

<strong>输出：</strong> 3

<strong>解释：</strong>​​​​​​​

- 对于 `n = 3`，可能的因数是 1 和 3。

- 对于 `k = 1`：每个子数组都只有一个元素。无法通过移动使数组排序。

- 对于 `k = 3`：单个子数组 `[3, 1, 2]` 可以通过左移一次得到 `[1, 2, 3]`，从而将数组排序。

- 只有 `k = 3` 可排序，因此答案是 3。

<strong>示例 2：</strong>

<strong>输入：</strong> nums = [7,6,5]

<strong>输出：</strong> 0

<strong>解释：</strong>

- 对于 `n = 3`，可能的因数是 1 和 3。

- 对于 `k = 1`：每个子数组都只有一个元素。无法通过移动使数组排序。

- 对于 `k = 3`：单个子数组 `[7, 6, 5]` 无法通过任何移动排序为非递减顺序。

- 没有任何可排序的 `k`，因此答案是 0。

<strong>示例 3：</strong>

<strong>输入：</strong> nums = [5,8]

<strong>输出：</strong> 3

<strong>解释：</strong>​​​​​​​

- 对于 `n = 2`，可能的因数是 1 和 2。

- 由于 `[5, 8]` 本身已经有序，每个因数都可排序。

- 因此答案是 `1 + 2 = 3`。

<strong>提示：</strong>

- `1 <= n == nums.length <= 10⁵`

- `1 <= nums[i] <= 10⁵`

## 二、思考过程

先抓住题目的对象与目标：**可排序整数求和**。它被标记为「数组、数学、枚举、排序」，难度为「困难」。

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
    def sortableIntegers(self, nums: list[int]) -> int:
        n = len(nums)
        tgt = sorted(nums)
        def is_rot(a, b):
            # is b a rotation of a
            k = len(a)
            lps = [0] * k
            j = 0
            for i in range(1, k):
                while j and b[i] != b[j]:
                    j = lps[j-1]
                if b[i] == b[j]:
                    j += 1
                lps[i] = j
            j = 0
            cnt = 0
            while cnt < 2 * k - 1:
                x = a[cnt % k]
                while j and x != b[j]:
                    j = lps[j-1]
                if x == b[j]:
                    j += 1
                if j == k:
                    return True
                cnt += 1
            return False
        ans = 0
        for k in range(1, n + 1):
            if n % k:
                continue
            ok = True
            for st in range(0, n, k):
                if not is_rot(nums[st:st+k], tgt[st:st+k]):
                    ok = False
                    break
            if ok:
                ans += k
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 6 处循环；首个循环在第 10 行：`for i in range(1, k):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 25 行 `return True`；第 27 行 `return False` |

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
    A["读题：可排序整数求和"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

