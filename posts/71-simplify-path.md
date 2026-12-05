---
title: "71. 简化路径"
problem_id: "71"
slug: "simplify-path"
difficulty: "中等"
category: "字符串"
tags: ["栈", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/simplify-path/"
generated: "2026-12-05"
---

# 71. 简化路径

> **难度**：中等　**主题**：栈 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/simplify-path/)

## 一、题意与约束

给你一个字符串 `path` ，表示指向某一文件或目录的 Unix 风格 <strong>绝对路径</strong>（以 `'/'` 开头），请你将其转化为 <strong>更加简洁的规范路径</strong>。

在 Unix 风格的文件系统中规则如下：

- 一个点 `'.'` 表示当前目录本身。

- 此外，两个点 `'..'` 表示将目录切换到上一级（指向父目录）。

- 任意多个连续的斜杠（即，`'//'` 或 `'///'`）都被视为单个斜杠 `'/'`。

- 任何其他格式的点（例如，`'...'` 或 `'....'`）均被视为有效的文件/目录名称。

返回的 <strong>简化路径</strong> 必须遵循下述格式：

- 始终以斜杠 `'/'` 开头。

- 两个目录名之间必须只有一个斜杠 `'/'` 。

- 最后一个目录名（如果存在）<strong>不能</strong>以 `'/'` 结尾。

- 此外，路径仅包含从根目录到目标文件或目录的路径上的目录（即，不含 `'.'` 或 `'..'`）。

返回简化后得到的 <strong>规范路径</strong> 。

<strong>示例 1：</strong>

<strong>输入：</strong>path = "/home/"

<strong>输出：</strong>"/home"

<strong>解释：</strong>

应删除尾随斜杠。

<strong>示例 2：</strong>

<strong>输入：</strong>path = "/home//foo/"

<strong>输出：</strong>"/home/foo"

<strong>解释：</strong>

多个连续的斜杠被单个斜杠替换。

<strong>示例 3：</strong>

<strong>输入：</strong>path = "/home/user/Documents/../Pictures"

<strong>输出：</strong>"/home/user/Pictures"

<strong>解释：</strong>

两个点 `".."` 表示上一级目录（父目录）。

<strong>示例 4：</strong>

<strong>输入：</strong>path = "/../"

<strong>输出：</strong>"/"

<strong>解释：</strong>

不可能从根目录上升一级目录。

<strong>示例 5：</strong>

<strong>输入：</strong>path = "/.../a/../b/c/../d/./"

<strong>输出：</strong>"/.../b/d"

<strong>解释：</strong>

`"..."` 在这个问题中是一个合法的目录名。

<strong>提示：</strong>

- `1 <= path.length <= 3000`

- `path` 由英文字母，数字，`'.'`，`'/'` 或 `'_'` 组成。

- `path` 是一个有效的 Unix 风格绝对路径。

## 二、思考过程

先抓住题目的对象与目标：**简化路径**。它被标记为「栈、字符串」，难度为「中等」。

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
    def simplifyPath(self, path: str) -> str:
        stack = []
        for part in path.split('/'):
            if part == '' or part == '.':
                continue
            if part == '..':
                if stack:
                    stack.pop()
            else:
                stack.append(part)
        return '/' + '/'.join(stack)

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 4 行：`for part in path.split('/'):` |
| 分支 | 4 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 栈保存待处理状态 |
| 返回 | 第 12 行 `return '/' + '/'.join(stack)` |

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
    A["读题：简化路径"] --> B["抽象：字符串"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **字符串** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

