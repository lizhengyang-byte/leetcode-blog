---
title: "1888. 使二进制字符串字符交替的最少反转次数"
problem_id: "1888"
slug: "minimum-number-of-flips-to-make-the-binary-string-alternating"
difficulty: "中等"
category: "动态规划"
tags: ["字符串", "动态规划", "滑动窗口"]
language: "Python 3"
source: "https://leetcode.cn/problems/minimum-number-of-flips-to-make-the-binary-string-alternating/"
generated: "2026-12-05"
---

# 1888. 使二进制字符串字符交替的最少反转次数

> **难度**：中等　**主题**：字符串 · 动态规划 · 滑动窗口　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/minimum-number-of-flips-to-make-the-binary-string-alternating/)

## 一、题意与约束

给你一个二进制字符串 `s` 。你可以按任意顺序执行以下两种操作任意次：

- <strong>类型 1 ：删除</strong> 字符串 `s` 的第一个字符并将它 <strong>添加</strong> 到字符串结尾。

- <strong>类型 2 ：选择</strong>字符串 `s` 中任意一个字符并将该字符 <strong>反转</strong>，也就是如果值为 `'0'` ，则反转得到 `'1'` ，反之亦然。

请你返回使 `s` 变成 <strong>交替</strong> 字符串的前提下， <strong>类型 2</strong>的 <strong>最少</strong> 操作次数 。

我们称一个字符串是 <strong>交替</strong> 的，需要满足任意相邻字符都不同。

- 比方说，字符串 `"010"` 和 `"1010"` 都是交替的，但是字符串 `"0100"` 不是。

<strong>示例 1：</strong>

```
输入：s = "111000"
输出：2
解释：执行第一种操作两次，得到 s = "100011" 。
然后对第三个和第六个字符执行第二种操作，得到 s = "101010" 。
```

<strong>示例 2：</strong>

```
输入：s = "010"
输出：0
解释：字符串已经是交替的。
```

<strong>示例 3：</strong>

```
输入：s = "1110"
输出：1
解释：对第二个字符执行第二种操作，得到 s = "1010" 。
```

<strong>提示：</strong>

- `1 <= s.length <= 10⁵`

- `s[i]` 要么是 `'0'` ，要么是 `'1'` 。

## 二、思考过程

先抓住题目的对象与目标：**使二进制字符串字符交替的最少反转次数**。它被标记为「字符串、动态规划、滑动窗口」，难度为「中等」。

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
    def minFlips(self, s):
        n=len(s); t=s+s; m=2*n
        eo=[0]*(m+1); ez=[0]*(m+1); oo=[0]*(m+1); oz=[0]*(m+1)
        for i in range(m):
            eo[i+1]=eo[i]+(1 if i%2==0 and t[i]=='1' else 0)
            ez[i+1]=ez[i]+(1 if i%2==0 and t[i]=='0' else 0)
            oo[i+1]=oo[i]+(1 if i%2==1 and t[i]=='1' else 0)
            oz[i+1]=oz[i]+(1 if i%2==1 and t[i]=='0' else 0)
        best=n
        for st in range(n):
            e=st+n
            if st%2==0:
                ones_even=eo[e]-eo[st]; zeros_even=ez[e]-ez[st]
                ones_odd=oo[e]-oo[st]; zeros_odd=oz[e]-oz[st]
            else:
                ones_even=oo[e]-oo[st]; zeros_even=oz[e]-oz[st]
                ones_odd=eo[e]-eo[st]; zeros_odd=ez[e]-ez[st]
            a=ones_even+zeros_odd
            b=zeros_even+ones_odd
            best=min(best,a,b)
        return best
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 2 处循环；首个循环在第 5 行：`for i in range(m):` |
| 分支 | 6 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 22 行 `return best` |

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
    A["读题：使二进制字符串字符交替的最少反转次数"] --> B["抽象：动态规划"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **动态规划** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

