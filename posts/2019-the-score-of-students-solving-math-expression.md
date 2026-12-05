---
title: "2019. 解出数学表达式的学生分数"
problem_id: "2019"
slug: "the-score-of-students-solving-math-expression"
difficulty: "困难"
category: "动态规划"
tags: ["栈", "记忆化", "数组", "哈希表", "数学", "字符串", "动态规划"]
language: "Python 3"
source: "https://leetcode.cn/problems/the-score-of-students-solving-math-expression/"
generated: "2026-12-05"
---

# 2019. 解出数学表达式的学生分数

> **难度**：困难　**主题**：栈 · 记忆化 · 数组 · 哈希表 · 数学 · 字符串 · 动态规划　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/the-score-of-students-solving-math-expression/)

## 一、题意与约束

给你一个字符串 `s` ，它 <strong>只</strong> 包含数字 `0-9` ，加法运算符 `'+'` 和乘法运算符 `'*'` ，这个字符串表示一个 <strong>合法</strong> 的只含有 <strong>个位数</strong><strong>数字</strong> 的数学表达式（比方说 `3+5*2`）。有 `n` 位小学生将计算这个数学表达式，并遵循如下 <strong>运算顺序</strong> ：

- 按照 <strong>从左到右</strong> 的顺序计算 <strong>乘法</strong> ，然后

- 按照 <strong>从左到右</strong> 的顺序计算 <strong>加法</strong> 。

给你一个长度为 `n` 的整数数组 `answers` ，表示每位学生提交的答案。你的任务是给 `answer` 数组按照如下 <strong>规则</strong> 打分：

- 如果一位学生的答案 <strong>等于</strong> 表达式的正确结果，这位学生将得到 `5` 分。

- 否则，如果答案由 <strong>一处或多处错误的运算顺序</strong> 计算得到，那么这位学生能得到 `2` 分。

- 否则，这位学生将得到 `0` 分。

请你返回所有学生的分数和。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/09/17/student_solving_math.png)

```
输入：s = "7+3*1*2", answers = [20,13,42]
输出：7
解释：如上图所示，正确答案为 13 ，因此有一位学生得分为 5 分：[20,13,42] 。
一位学生可能通过错误的运算顺序得到结果 20 ：7+3=10，10*1=10，10*2=20 。所以这位学生得分为 2 分：[20,13,42] 。
所有学生得分分别为：[2,5,0] 。所有得分之和为 2+5+0=7 。
```

<strong>示例 2：</strong>

```
输入：s = "3+5*2", answers = [13,0,10,13,13,16,16]
输出：19
解释：表达式的正确结果为 13 ，所以有 3 位学生得到 5 分：[13,0,10,13,13,16,16] 。
学生可能通过错误的运算顺序得到结果 16 ：3+5=8，8*2=16 。所以两位学生得到 2 分：[13,0,10,13,13,16,16] 。
所有学生得分分别为：[5,0,0,5,5,2,2] 。所有得分之和为 5+0+0+5+5+2+2=19 。
```

<strong>示例 3：</strong>

```
输入：s = "6+0*1", answers = [12,9,6,4,8,6]
输出：10
解释：表达式的正确结果为 6 。
如果一位学生通过错误的运算顺序计算该表达式，结果仍为 6 。
根据打分规则，运算顺序错误的学生也将得到 5 分（因为他们仍然得到了正确的结果），而不是 2 分。
所有学生得分分别为：[0,0,5,0,0,5] 。所有得分之和为 10 分。
```

<strong>提示：</strong>

- `3 <= s.length <= 31`

- `s` 表示一个只包含 `0-9` ，`'+'` 和 `'*'` 的合法表达式。

- 表达式中所有整数运算数字都在闭区间 `[0, 9]` 以内。

- `1 <=` 数学表达式中所有运算符数目（`'+'` 和 `'*'`） `<= 15`

- 测试数据保证正确表达式结果在范围 `[0, 1000]` 以内。

- 测试用例保证乘法中间步骤中的值永远不会超过 `10⁹`。

- `n == answers.length`

- `1 <= n <= 10⁴`

- `0 <= answers[i] <= 1000`

## 二、思考过程

先抓住题目的对象与目标：**解出数学表达式的学生分数**。它被标记为「栈、记忆化、数组、哈希表」，难度为「困难」。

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
    def scoreOfStudents(self, s, answers):
        # correct value with precedence
        def calc(expr):
            nums=[]; ops=[]
            cur=0
            for ch in expr:
                if ch.isdigit(): cur=cur*10+int(ch)
                else: nums.append(cur); cur=0; ops.append(ch)
            nums.append(cur)
            # multiplication first
            st=[nums[0]]
            for op,v in zip(ops,nums[1:]):
                if op=='*': st[-1]*=v
                else: st.append(v)
            return sum(st)
        correct=calc(s)
        # possible values with any parenthesization
        from functools import lru_cache
        nums=[]; ops=[]
        cur=0
        for ch in s:
            if ch.isdigit(): cur=cur*10+int(ch)
            else: nums.append(cur); cur=0; ops.append(ch)
        nums.append(cur)
        @lru_cache(None)
        def vals(i,j):
            if i==j: return frozenset([nums[i]])
            out=set()
            for k in range(i,j):
                for a in vals(i,k):
                    for b in vals(k+1,j):
                        v=a+b if ops[k]=='+' else a*b
                        if v<=10000: out.add(v)
            return frozenset(out)
        possible=vals(0,len(nums)-1)
        res=0
        for a in answers:
            if a==correct: res+=5
            elif a in possible: res+=2
        return res
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 7 行：`for ch in expr:` |
| 分支 | 11 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 16 行 `return sum(st)`；第 28 行 `if i==j: return frozenset([nums[i]])` |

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
    A["读题：解出数学表达式的学生分数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

