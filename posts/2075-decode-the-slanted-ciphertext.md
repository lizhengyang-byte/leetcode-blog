---
title: "2075. 解码斜向换位密码"
problem_id: "2075"
slug: "decode-the-slanted-ciphertext"
difficulty: "中等"
category: "字符串"
tags: ["字符串", "模拟"]
language: "Python 3"
source: "https://leetcode.cn/problems/decode-the-slanted-ciphertext/"
generated: "2026-12-05"
---

# 2075. 解码斜向换位密码

> **难度**：中等　**主题**：字符串 · 模拟　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/decode-the-slanted-ciphertext/)

## 一、题意与约束

字符串 `originalText` 使用 <strong>斜向换位密码</strong> ，经由 <strong>行数固定</strong> 为 `rows` 的矩阵辅助，加密得到一个字符串 `encodedText` 。

`originalText` 先按从左上到右下的方式放置到矩阵中。

![题面示意图](https://assets.leetcode.com/uploads/2021/11/07/exa11.png)

先填充蓝色单元格，接着是红色单元格，然后是黄色单元格，以此类推，直到到达 `originalText` 末尾。箭头指示顺序即为单元格填充顺序。所有空单元格用 `' '` 进行填充。矩阵的列数需满足：用 `originalText` 填充之后，最右侧列 <strong>不为空</strong> 。

接着按行将字符附加到矩阵中，构造 `encodedText` 。

![题面示意图](https://assets.leetcode.com/uploads/2021/11/07/exa12.png)

先把蓝色单元格中的字符附加到 `encodedText` 中，接着是红色单元格，最后是黄色单元格。箭头指示单元格访问顺序。

例如，如果 `originalText = "cipher"` 且 `rows = 3` ，那么我们可以按下述方法将其编码：

![题面示意图](https://assets.leetcode.com/uploads/2021/10/25/desc2.png)

蓝色箭头标识 `originalText` 是如何放入矩阵中的，红色箭头标识形成 `encodedText` 的顺序。在上述例子中，`encodedText = "ch ie pr"` 。

给你编码后的字符串 `encodedText` 和矩阵的行数 `rows` ，返回源字符串 `originalText` 。

<strong>注意：</strong>`originalText` <strong>不</strong> 含任何尾随空格 `' '` 。生成的测试用例满足 <strong>仅存在一个</strong> 可能的 `originalText` 。

<strong>示例 1：</strong>

```
输入：encodedText = "ch ie pr", rows = 3
输出："cipher"
解释：此示例与问题描述中的例子相同。
```

<strong>示例 2：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/10/26/exam1.png)

```
输入：encodedText = "iveo eed l te olc", rows = 4
输出："i love leetcode"
解释：上图标识用于编码 originalText 的矩阵。 
蓝色箭头展示如何从 encodedText 找到 originalText 。
```

<strong>示例 3：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/10/26/eg2.png)

```
输入：encodedText = "coding", rows = 1
输出："coding"
解释：由于只有 1 行，所以 originalText 和 encodedText 是相同的。
```

<strong>示例 4：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2021/10/26/exam3.png)

```
输入：encodedText = " b ac", rows = 2
输出：" abc"
解释：originalText 不能含尾随空格，但它可能会有一个或者多个前置空格。
```

<strong>提示：</strong>

- `0 <= encodedText.length <= 10⁶`

- `encodedText` 仅由小写英文字母和 `' '` 组成

- `encodedText` 是对某个 <strong>不含</strong> 尾随空格的 `originalText` 的一个有效编码

- `1 <= rows <= 1000`

- 生成的测试用例满足 <strong>仅存在一个</strong> 可能的 `originalText`

## 二、思考过程

先抓住题目的对象与目标：**解码斜向换位密码**。它被标记为「字符串、模拟」，难度为「中等」。

第一层思考：字符串问题的核心是“前缀/后缀/模式”的复用。哈希、KMP、字典树或后缀结构都是把重复比较压缩成可复用的信息。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **字符串**。形式化建模如下：

字符串 $s=s_0s_1\cdots s_{n-1}$ 的前缀函数定义为
$$\pi[i]=\max\lbrace k<i: s[0..k-1]=s[i-k+1..i]\rbrace.$$
它刻画“既是前缀又是后缀”的最长长度，使模式匹配在均摊 $O(n)$ 内完成。

![字符串结构示意图](../assets/diagrams/string.svg)

*图：前缀复用：预处理模式，文本指针不回溯。*

## 四、算法设计

1. 确定前缀/模式结构
2. 预处理哈希或前缀函数
3. 线性扫描匹配
4. 汇总匹配位置

## 五、代码实现

```python3
class Solution:
    def decodeCiphertext(self, encodedText, primaryRows):
        rows=[]
        L=len(encodedText)//primaryRows
        for i in range(primaryRows): rows.append(encodedText[i*L:(i+1)*L])
        res=[]; R=primaryRows
        for start in range(L):
            r=0; c=start
            while r<R and c<L:
                res.append(rows[r][c]); r+=1; c+=1
        return ''.join(res).rstrip()
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 3 处循环；首个循环在第 5 行：`for i in range(primaryRows): rows.append(encodedText[i*L:(i+1)*L])` |
| 分支 | 0 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 11 行 `return ''.join(res).rstrip()` |

代码的骨架是“维护 字符串 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

前缀函数保持“最长真前缀等于后缀”的定义；失配时沿 border 链回退不会跳过可行长度。

## 八、复杂度分析

- **时间**：O(n)（一次扫描）或 O(n log n)
- **空间**：O(n)（前缀/后缀结构）

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空串
- 大小写与字符集
- 前缀函数下标偏移

## 十、算法地图

```mermaid
flowchart LR
    A["读题：解码斜向换位密码"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

