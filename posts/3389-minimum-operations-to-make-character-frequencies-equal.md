---
title: "3389. 使字符频率相等的最少操作次数"
problem_id: "3389"
slug: "minimum-operations-to-make-character-frequencies-equal"
difficulty: "困难"
category: "动态规划"
tags: ["哈希表", "字符串", "动态规划", "计数", "枚举"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-operations-to-make-character-frequencies-equal/"
generated: "2026-12-05"
---

# 3389. 使字符频率相等的最少操作次数

> **难度**：困难　**主题**：哈希表 · 字符串 · 动态规划 · 计数 · 枚举　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-operations-to-make-character-frequencies-equal/)

## 一、题意与约束

给你一个字符串 `s` 。

如果字符串 `t` 中的字符出现次数相等，那么我们称 `t` 为 <strong>好的</strong> 。

你可以执行以下操作 <strong>任意次</strong> ：

- 从 `s` 中删除一个字符。

- 往 `s` 中添加一个字符。

- 将 `s` 中一个字母变成字母表中下一个字母。

<strong>注意</strong> ，第三个操作不能将 `'z'` 变为 `'a'` 。

请你返回将 `s` 变 <strong>好</strong> 的 <strong>最少</strong> 操作次数。

<strong>示例 1：</strong>

<strong>输入：</strong>s = "acab"

<strong>输出：</strong>1

<strong>解释：</strong>

删掉一个字符 `'a'` ，`s` 变为好的。

<strong>示例 2：</strong>

<strong>输入：</strong>s = "wddw"

<strong>输出：</strong>0

<strong>解释：</strong>

`s` 一开始就是好的，所以不需要执行任何操作。

<strong>示例 3：</strong>

<strong>输入：</strong>s = "aaabc"

<strong>输出：</strong>2

<strong>解释：</strong>

通过以下操作，将 `s` 变好：

- 将一个 `'a'` 变为 `'b'` 。

- 往 `s` 中插入一个 `'c'` 。

<strong>提示：</strong>

- `1 <= s.length <= 2 * 10⁴`

- `s` 只包含小写英文字母。

## 二、思考过程

先抓住题目的对象与目标：**使字符频率相等的最少操作次数**。它被标记为「哈希表、字符串、动态规划、计数」，难度为「困难」。

第一层思考：把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **动态规划**。形式化建模如下：

设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。

![动态规划结构示意图](../assets/diagrams/dp.svg)

*图：状态依赖图：先算前驱，再算当前状态。*

## 四、算法设计

1. 定义状态与答案的对应关系
2. 写出转移方程和初值
3. 按依赖顺序递推
4. 从目标状态取答案

## 五、代码实现

```python3
class Solution:
    def makeStringGood(self, s: str) -> int:
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        mx = max(cnt)
        ans = len(s)

        def work(target):
            dp = [0] * 27
            for i in range(25, -1, -1):
                dp[i] = min(cnt[i], abs(target - cnt[i])) + dp[i + 1]
                if i + 1 < 26 and cnt[i + 1] < target:
                    deficit = target - cnt[i + 1]
                    need = cnt[i] - target if cnt[i] > target else cnt[i]
                    dp[i] = min(dp[i], max(deficit, need) + dp[i + 2])
            return dp[0]

        for target in range(1, mx + 1):
            ans = min(ans, work(target))
        return ans

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 4 行：`for ch in s:` |
| 分支 | 2 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 17 行 `return dp[0]`；第 21 行 `return ans` |

代码的骨架是“维护 动态规划 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。

## 八、复杂度分析

- **时间**：O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)
- **空间**：O(状态数)，可用滚动数组压缩

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 初始化是否覆盖空状态/长度为 1 的状态
- 转移顺序是否保证前驱先算
- 答案取最大值还是计数相加

## 十、算法地图

```mermaid
flowchart LR
    A["读题：使字符频率相等的最少操作次数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

