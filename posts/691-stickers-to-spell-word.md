---
title: "691. 贴纸拼词"
problem_id: "691"
slug: "stickers-to-spell-word"
difficulty: "困难"
category: "动态规划"
tags: ["位运算", "记忆化", "数组", "哈希表", "字符串", "动态规划", "回溯", "位掩码"]
language: "Python 3"
source: "https://leetcode.cn/problems/stickers-to-spell-word/"
generated: "2026-12-05"
---

# 691. 贴纸拼词

> **难度**：困难　**主题**：位运算 · 记忆化 · 数组 · 哈希表 · 字符串 · 动态规划 · 回溯 · 位掩码　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/stickers-to-spell-word/)

## 一、题意与约束

我们有 `n` 种不同的贴纸。每个贴纸上都有一个小写的英文单词。

您想要拼写出给定的字符串 `target` ，方法是从收集的贴纸中切割单个字母并重新排列它们。如果你愿意，你可以多次使用每个贴纸，每个贴纸的数量是无限的。

返回你需要拼出 `target` 的最小贴纸数量。如果任务不可能，则返回 `-1` 。

<strong>注意：</strong>在所有的测试用例中，所有的单词都是从 `1000` 个最常见的美国英语单词中随机选择的，并且 `target` 被选择为两个随机单词的连接。

<strong>示例 1：</strong>

```
输入： stickers = ["with","example","science"], target = "thehat"
输出：3
解释：
我们可以使用 2 个 "with" 贴纸，和 1 个 "example" 贴纸。
把贴纸上的字母剪下来并重新排列后，就可以形成目标 “thehat“ 了。
此外，这是形成目标字符串所需的最小贴纸数量。
```

<strong>示例 2:</strong>

```
输入：stickers = ["notice","possible"], target = "basicbasic"
输出：-1
解释：我们不能通过剪切给定贴纸的字母来形成目标“basicbasic”。
```

<strong>提示:</strong>

- `n == stickers.length`

- `1 <= n <= 50`

- `1 <= stickers[i].length <= 10`

- `1 <= target.length <= 15`

- `stickers[i]` 和 `target` 由小写英文单词组成

## 二、思考过程

先抓住题目的对象与目标：**贴纸拼词**。它被标记为「位运算、记忆化、数组、哈希表」，难度为「困难」。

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
from functools import lru_cache

class Solution:
    def minStickers(self, stickers: list[str], target: str) -> int:
        n = len(target)
        freq = []
        for st in stickers:
            f = [0] * 26
            for c in st:
                f[ord(c) - 97] += 1
            freq.append(f)

        @lru_cache(maxsize=None)
        def dp(mask: int) -> int:
            if mask == (1 << n) - 1:
                return 0
            first = next(i for i in range(n) if not (mask >> i & 1))
            res = 10 ** 9
            for f in freq:
                if f[ord(target[first]) - 97] == 0:
                    continue
                rem = f[:]
                nm = mask
                for i, c in enumerate(target):
                    if not (nm >> i & 1) and rem[ord(c) - 97] > 0:
                        rem[ord(c) - 97] -= 1
                        nm |= 1 << i
                res = min(res, 1 + dp(nm))
            return res

        ans = dp(0)
        return ans if ans < 10 ** 9 else -1

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 5 处循环；首个循环在第 7 行：`for st in stickers:` |
| 分支 | 5 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 数组/表结构承载状态 |
| 返回 | 第 16 行 `return 0`；第 29 行 `return res` |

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
    A["读题：贴纸拼词"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

