---
title: "3998. 使用子序列排序转换二进制字符串"
problem_id: "3998"
slug: "transform-binary-string-using-subsequence-sort"
difficulty: "中等"
category: "综合算法"
tags: []
language: "Python 3"
source: "https://leetcode.cn/problems/transform-binary-string-using-subsequence-sort/"
generated: "2026-12-04"
---

# 3998. 使用子序列排序转换二进制字符串

> **难度**：中等　**主题**：算法　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/transform-binary-string-using-subsequence-sort/)

## 一、题意与约束

给你一个二进制字符串 `s`。

另给定一个字符串数组 `strs`，其中每个 `strs[i]` 的长度都与 `s` <strong>相同</strong>，并且仅由字符 `'0'`、`'1'` 和 `'?'` 组成。每个 `'?'` 都可以替换为 `'0'` 或 `'1'`。

你可以执行以下操作任意次（也可以不执行）：

- 选择 `s` 的任意一个<strong>子序列</strong> `sub`。

- 将 `sub` 按<strong>非递减</strong> 顺序排序。

- 用排序后的 `sub` 替换 `s` 中被选中的 <strong>子序列</strong>，其余字符保持不变。

返回一个布尔数组 `ans`。如果可以将 `strs[i]` 中的所有 `'?'` 替换为 `'0'` 或 `'1'`，并使用上述操作将 `s` 转换为替换后的字符串，则 `ans[i]` 为 `true`；否则为 `false`。

<strong>子序列</strong> 是指通过删除一个序列中的某些元素或不删除任何元素，并且不改变剩余元素相对顺序后得到的序列。

<strong>示例 1：</strong>

<strong>输入：</strong> s = "101", strs = ["1?1","0?1","0?0"]

<strong>输出：</strong> [true,true,false]

<strong>解释：</strong>

| i | strs[i] | 替换方式 | 替换后的 strs[i] | 操作 | 结果 |
| --- | --- | --- | --- | --- | --- |
| 0 | "1?1" | ? → 0 | "101" | 与 s 相同。 | true |
| 1 | "0?1" | ? → 1 | "011" | 选择 s 中下标为 [0..2] 的子序列，得到 "101" 。 将 "101" 排序后得到 "011" = strs[i] 。 | true |
| 2 | "0?0" | ? → 0 或 1 | "000" 或 "010" | 无法实现。 | false |

因此，`ans = [true, true, false]`。

<strong>示例 2：</strong>

<strong>输入：</strong> s = "1100", strs = ["0011","11?1","1?1?"]

<strong>输出：</strong> [true,false,true]

<strong>解释：</strong>

| i | strs[i] | 替换方式 | 替换后的 strs[i] | 操作 | 结果 |
| --- | --- | --- | --- | --- | --- |
| 0 | "0011" | - | "0011" | 选择 s 中下标为 [0..3] 的子序列，得到 "1100" 。 将 "1100" 排序后得到 "0011" = strs[i] 。 | true |
| 1 | "11?1" | ? → 0 | "1101" | 无法实现。 | false |
| 2 | "1?1?" | 第一个 ? → 0 第二个 ? → 0 | "1010" | 选择 s 中下标为 [1, 2] 的子序列，得到 "10" 。 将 "10" 排序后得到 "01" ，因此 s = "1 01 0" 。 | true |

因此，`ans = [true, false, true]`。

<strong>示例 3：</strong>

<strong>输入：</strong> s = "1010", strs = ["0011"]

<strong>输出：</strong> [true]

<strong>解释：</strong>

| i | strs[i] | 替换方式 | 替换后的 strs[i] | 操作 | 结果 |
| --- | --- | --- | --- | --- | --- |
| 0 | "0011" | - | "0011" | 选择 s 中下标为 [0, 2, 3] 的子序列，得到 "110" 。 将 "110" 排序后得到 "011" ，因此 s = "0 0 11" = strs[i] 。 | true |

因此，`ans = [true]`。

<strong>提示：</strong>

- `1 <= n == s.length <= 2000`

- `s[i]` 为 `'0'` 或 `'1'`。

- `1 <= strs.length <= 2000`

- `strs[i].length == n`

- `strs[i]` 仅由 `'0'`、`'1'` 和 `'?'` 组成。

## 二、思考过程

先抓住题目的对象与目标：**使用子序列排序转换二进制字符串**。它被标记为「基础算法」，难度为「中等」。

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

class Solution:
    def transformStr(self, s: str, strs: List[str]) -> List[bool]:
        n = len(s)
        Z = s.count('0')
        need_pref = []
        c = 0
        for ch in s:
            if ch == '0':
                c += 1
            need_pref.append(c)
        res = []
        for t in strs:
            fixedz = t.count('0')
            q = t.count('?')
            need = Z - fixedz
            if need < 0 or need > q:
                res.append(False)
                continue
            zeros0 = t.count('0')
            used = 0
            cur = 0
            ok = True
            for i in range(n):
                ch = t[i]
                if ch == '0':
                    cur += 1
                elif ch == '?':
                    if used < need:
                        used += 1
                        cur += 1
                if cur < need_pref[i]:
                    ok = False
                    break
            res.append(ok)
        return res

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 8 行：`for ch in s:` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 36 行 `return res` |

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
    A["读题：使用子序列排序转换二进制字符串"] --> B["抽象：综合算法"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **综合算法** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

