---
title: "LCP 82. 万灵之树"
problem_id: "LCP 82"
slug: "cnHoX6"
difficulty: "困难"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/cnHoX6/"
generated: "2026-12-05"
---

# LCP 82. 万灵之树

> **难度**：困难　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/cnHoX6/)

## 一、题意与约束

探险家小扣终于来到了万灵之树前，挑战最后的谜题。
已知小扣拥有足够数量的链接节点和 `n` 颗幻境宝石，`gem[i]` 表示第 `i` 颗宝石的数值。现在小扣需要使用这些链接节点和宝石组合成一颗二叉树，其组装规则为：
- 链接节点将作为二叉树中的非叶子节点，且每个链接节点必须拥有 `2` 个子节点；
- 幻境宝石将作为二叉树中的叶子节点，所有的幻境宝石都必须被使用。

能量首先进入根节点，而后将按如下规则进行移动和记录：
- 若能量首次到达该节点时：
 - 记录数字 `1`；
 - 若该节点为叶节点，将额外记录该叶节点的数值；
- 若存在未到达的子节点，则选取未到达的一个子节点（优先选取左子节点）进入；
- 若无子节点或所有子节点均到达过，此时记录 `9`，并回到当前节点的父节点（若存在）。

如果最终记下的数依序连接成一个整数 `num`，满足 $num \mod~p=target$，则视为解开谜题。
请问有多少种二叉树的组装方案，可以使得最终记录下的数字可以解开谜题

**注意：**
- 两棵结构不同的二叉树，作为不同的组装方案
- 两棵结构相同的二叉树且存在某个相同位置处的宝石编号不同，也作为不同的组装方案
- 可能存在数值相同的两颗宝石

**示例 1：**
> 输入：`gem = [2,3]`
> `p = 100000007`
> `target = 11391299`
>
> 输出：`1`
>
> 解释：
> 包含 `2` 个叶节点的结构只有一种。
> 假设 B、C 节点的值分别为 3、2，对应 target 为 11391299，如下图所示。
> 11391299 % 100000007 = 11391299，满足条件;
> 假设 B、C 节点的值分别为 2、3，对应 target 为 11291399;
> 11291399 % 100000007 = 11291399，不满足条件；
> 因此只存在 1 种方案，返回 1
![万灵 (1).gif](https://pic.leetcode.cn/1682397079-evMssw-%E4%B8%87%E7%81%B5%20\(1\).gif){:height=300px}

**示例 2：**
> 输入：`gem = [3,21,3]`
> `p = 7`
> `target = 5`
>
> 输出：`4`
>
> 解释：
包含 `3` 个叶节点树结构有两种，列举如下：
满足条件的组合有四种情况：
> 当结构为下图（1）时：叶子节点的值为 [3,3,21] 或 [3,3,21]，得到的整数为 `11139139912199`。
> 当结构为下图（2）时：叶子节点的值为 [21,3,3] 或 [21,3,3]，得到的整数为 `11219113913999`。
![image.png](https://pic.leetcode.cn/1682322894-vfqJIV-image.png){:width=500px}

**提示：**
- `1 <= gem.length <= 9`
- `0 <= gem[i] <= 10^9`
- `1 <= p <= 10^9`，保证 $p$ 为素数。
- `0 <= target < p`
- 存在 2 组 `gem.length == 9` 的用例

## 二、思考过程

先抓住题目的对象与目标：**万灵之树**。它被标记为「基础算法」，难度为「困难」。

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

```python3
from typing import List
from functools import cache
from collections import Counter
from math import perm


class Solution:
    def treeOfInfiniteSouls(self, gem: List[int], p: int, target: int) -> int:
        if p in (2, 5):
            if target == 9 % p:
                return perm(len(gem) * 2 - 2, len(gem) - 1)
            else:
                return 0
        LIMIT = len(gem) - len(gem) // 3
        r10 = pow(10, p - 2, p)
        def iter_mask(mask):
            current = 0
            while True:
                current = (((current | ~mask) + 1) & mask)
                if current == mask:
                    break
                else:
                    yield current, (~current & mask)

        @cache
        def get_length(mask):
            size = -2
            for i, g in enumerate(gem):
                if (1 << i) & mask:
                    size += 4 + len(str(g))
            return size

        @cache
        def find_all(mask):
            if mask.bit_count() == 1:
                return [int('1' + str(gem[mask.bit_length() - 1]) + '9') % p]
            result = []
            for left, right in iter_mask(mask):
                left_length = get_length(left)
                right_length = get_length(right)
                base = pow(10, left_length + right_length + 1, p)
                mul = pow(10, right_length + 1, p)
                for lr in find_all(left):
                    lm = lr * mul + base + 9
                    for rr in find_all(right):
                        result.append((lm + rr * 10) % p)
            return result

        @cache
        def find_all_counter(mask):
            return Counter(find_all(mask))

        def find_target(mask, target_list):
            if mask.bit_count() <= LIMIT:
                return sum(find_all_counter(mask).get(t, 0) for t in target_list)
            count = 0
            for left, right in iter_mask(mask):
                left_length = get_length(left)
                right_length = get_length(right)
                base = pow(10, left_length + right_length + 1, p)
                if left.bit_count() <= right.bit_count():
                    mul = pow(10, right_length + 1, p)
                    rr_list = []
                    for lr in find_all(left):
                        lm = lr * mul + base + 9
                        rr_list.extend(((t - lm) * r10) % p
                                       for t in target_list)
                    count += find_target(right, rr_list)
                else:
                    mulr = pow(r10, right_length + 1, p)
                    lr_list = []
                    for rr in find_all(right):
                        rm = base + 9 + rr * 10
                        lr_list.extend(((t - rm) * mulr) % p
                                        for t in target_list)
                    count += find_target(left, lr_list)
            return count

        return find_target((1 << len(gem)) - 1, [target])

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 7 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 18 行：`while True:` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 11 行 `return perm(len(gem) * 2 - 2, len(gem) - 1)`；第 13 行 `return 0` |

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
    A["读题：万灵之树"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **综合算法** 的迁移训练。深读要回到“问题归约”：把新题化成已知的图、序列、计数或搜索模型。归约的代价必须算进复杂度；若归约后规模变大，原算法可能不再是多项式。先证明归约等价，再谈优化。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
