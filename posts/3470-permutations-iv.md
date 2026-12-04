---
title: "3470. 全排列 IV"
problem_id: "3470"
slug: "permutations-iv"
difficulty: "困难"
category: "回溯与搜索"
tags: ["数组", "数学", "组合数学", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/permutations-iv/"
generated: "2026-12-04"
---

# 3470. 全排列 IV

> **难度**：困难　**主题**：数组 · 数学 · 组合数学 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/permutations-iv/)

## 一、题意与约束

给你两个整数 `n` 和 `k`，一个 <strong>交替排列</strong>是前 `n` 个正整数的排列，且任意相邻 <strong>两个</strong> 元素不都为奇数或都为偶数。

返回第 <strong>k</strong>个 <strong>交替排列</strong>，并按 <strong>字典序</strong> 排序。如果有效的 <strong>交替排列</strong>少于 `k` 个，则返回一个空列表。

<strong>示例 1</strong>

<strong>输入：</strong>n = 4, k = 6

<strong>输出：</strong>[3,4,1,2]

<strong>解释：</strong>

`[1, 2, 3, 4]` 的交替排列按字典序排序后为：

- `[1, 2, 3, 4]`

- `[1, 4, 3, 2]`

- `[2, 1, 4, 3]`

- `[2, 3, 4, 1]`

- `[3, 2, 1, 4]`

- `[3, 4, 1, 2]` ← 第 6 个排列

- `[4, 1, 2, 3]`

- `[4, 3, 2, 1]`

由于 `k = 6`，我们返回 `[3, 4, 1, 2]`。

<strong>示例 2</strong>

<strong>输入：</strong>n = 3, k = 2

<strong>输出：</strong>[3,2,1]

<strong>解释：</strong>

`[1, 2, 3]` 的交替排列按字典序排序后为：

- `[1, 2, 3]`

- `[3, 2, 1]` ← 第 2 个排列

由于 `k = 2`，我们返回 `[3, 2, 1]`。

<strong>示例 3</strong>

<strong>输入：</strong>n = 2, k = 3

<strong>输出：</strong>[]

<strong>解释：</strong>

`[1, 2]` 的交替排列按字典序排序后为：

- `[1, 2]`

- `[2, 1]`

只有 2 个交替排列，但 `k = 3` 超出了范围。因此，我们返回一个空列表 `[]`。

<strong>提示：</strong>

- `1 <= n <= 100`

- `1 <= k <= 10¹⁵`

## 二、思考过程

先抓住题目的对象与目标：**全排列 IV**。它被标记为「数组、数学、组合数学、枚举」，难度为「困难」。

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
from typing import List
class Solution:
    def permute(self, n: int, k: int) -> List[int]:
        # H[o][e][p]: permutations of fixed distinct o odd / e even, first parity p
        H=[[[0,0] for _ in range(n+1)] for _ in range(n+1)]
        H[0][0][0]=H[0][0][1]=1
        for s in range(1,n+1):
            for o in range(s+1):
                e=s-o
                if o: H[o][e][1]=o*H[o-1][e][0]
                if e: H[o][e][0]=e*H[o][e-1][1]
        o=(n+1)//2;e=n//2
        odds=[i for i in range(1,n+1,2)]
        evens=[i for i in range(2,n+1,2)]
        ans=[];prev=-1
        for _ in range(n):
            if prev<0:
                cand=sorted(odds+evens)
            elif prev&1:
                cand=evens[:]
            else:
                cand=odds[:]
            chosen=None
            for x in cand:
                if x&1:
                    cnt=H[(o-1)][e][0]
                    ni=odds.index(x)
                else:
                    cnt=H[o][e-1][1]
                    ni=evens.index(x)
                if k>cnt:
                    k-=cnt
                else:
                    chosen=x;break
            if chosen is None:return []
            ans.append(chosen)
            if chosen&1:
                o-=1;odds.remove(chosen)
            else:
                e-=1;evens.remove(chosen)
            prev=chosen
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 5 行：`H=[[[0,0] for _ in range(n+1)] for _ in range(n+1)]` |
| 分支 | 12 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 35 行 `if chosen is None:return []`；第 42 行 `return ans` |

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
    A["读题：全排列 IV"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

