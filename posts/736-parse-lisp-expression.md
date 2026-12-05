---
title: "736. Lisp 语法解析"
problem_id: "736"
slug: "parse-lisp-expression"
difficulty: "困难"
category: "哈希表"
tags: ["栈", "递归", "哈希表", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/parse-lisp-expression/"
generated: "2026-12-05"
---

# 736. Lisp 语法解析

> **难度**：困难　**主题**：栈 · 递归 · 哈希表 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/parse-lisp-expression/)

## 一、题意与约束

给你一个类似 Lisp 语句的字符串表达式 `expression`，求出其计算结果。

表达式语法如下所示:

- 表达式可以为整数，<strong>let</strong> 表达式，<strong>add</strong> 表达式，<strong>mult</strong> 表达式，或赋值的变量。表达式的结果总是一个整数。

- (整数可以是正整数、负整数、0)

- <strong>let</strong> 表达式采用 `"(let v<sub>1</sub>e<sub>1</sub>v<sub>2</sub>e<sub>2</sub>... v<sub>n</sub>e<sub>n</sub>expr)"` 的形式，其中 `let` 总是以字符串 `"let"`来表示，接下来会跟随一对或多对交替的变量和表达式，也就是说，第一个变量 `v<sub>1</sub>`被分配为表达式 `e<sub>1</sub>` 的值，第二个变量 `v<sub>2</sub>` 被分配为表达式 `e<sub>2</sub>` 的值，<strong>依次类推</strong>；最终 `let` 表达式的值为 `expr`表达式的值。

- <strong>add</strong>表达式表示为 `"(add e<sub>1</sub>e<sub>2</sub>)"` ，其中 `add` 总是以字符串 `"add"` 来表示，该表达式总是包含两个表达式 `e<sub>1</sub>`、`e<sub>2</sub>` ，最终结果是 `e<sub>1</sub>` 表达式的值与 `e<sub>2</sub>` 表达式的值之 <strong>和</strong>。

- <strong>mult</strong> 表达式表示为 `"(mult e<sub>1</sub>e<sub>2</sub>)"` ，其中 `mult` 总是以字符串 `"mult"` 表示，该表达式总是包含两个表达式 `e<sub>1</sub>`、`e<sub>2</sub>`，最终结果是 `e<sub>1</sub>` 表达式的值与 `e<sub>2</sub>` 表达式的值之<strong>积</strong>。

- 在该题目中，变量名以小写字符开始，之后跟随 0 个或多个小写字符或数字。为了方便，`"add"` ，`"let"` ，`"mult"` 会被定义为 "关键字" ，不会用作变量名。

- 最后，要说一下作用域的概念。计算变量名所对应的表达式时，在计算上下文中，首先检查最内层作用域（按括号计），然后按顺序依次检查外部作用域。测试用例中每一个表达式都是合法的。有关作用域的更多详细信息，请参阅示例。

<strong>示例 1：</strong>

```
输入：expression = "(let x 2 (mult x (let x 3 y 4 (add x y))))"
输出：14
解释：
计算表达式 (add x y), 在检查变量 x 值时，
在变量的上下文中由最内层作用域依次向外检查。
首先找到 x = 3, 所以此处的 x 值是 3 。
```

<strong>示例 2：</strong>

```
输入：expression = "(let x 3 x 2 x)"
输出：2
解释：let 语句中的赋值运算按顺序处理即可。
```

<strong>示例 3：</strong>

```
输入：expression = "(let x 1 y 2 x (add x y) (add x y))"
输出：5
解释：
第一个 (add x y) 计算结果是 3，并且将此值赋给了 x 。 
第二个 (add x y) 计算结果是 3 + 2 = 5 。
```

<strong>提示：</strong>

- `1 <= expression.length <= 2000`

- `exprssion` 中不含前导和尾随空格

- `expressoin` 中的不同部分（token）之间用单个空格进行分隔

- 答案和所有中间计算结果都符合 <strong>32-bit</strong> 整数范围

- 测试用例中的表达式均为合法的且最终结果为整数

## 二、思考过程

先抓住题目的对象与目标：**Lisp 语法解析**。它被标记为「栈、递归、哈希表、字符串」，难度为「困难」。

第一层思考：需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **哈希表**。形式化建模如下：

把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。

![哈希表结构示意图](../assets/diagrams/hash.svg)

*图：桶与链地址法：键经哈希进入桶，冲突串成链。*

## 四、算法设计

1. 选择键与值
2. 边扫描边插入/查询
3. 命中时更新答案
4. 处理重复键

## 五、代码实现

```python3
class Solution:
    def evaluate(self, expression: str) -> int:
        self.toks = expression.replace('(', ' ( ').replace(')', ' ) ').split()
        self.pos = 0
        return self._parse({})

    def _peek(self):
        return self.toks[self.pos]

    def _parse(self, env):
        t = self._peek()
        if t == '(':
            self.pos += 1
            op = self.toks[self.pos]
            self.pos += 1
            if op == 'let':
                local = dict(env)
                while self._peek() != ')':
                    peek = self._peek()
                    if peek == '(' or peek[0].isdigit() or peek[0] == '-':
                        break
                    var = peek
                    if self.toks[self.pos + 1] == ')':
                        break
                    self.pos += 1
                    local[var] = self._parse(local)
                val = self._parse(local)
                self.pos += 1
                return val
            elif op == 'add':
                a = self._parse(env)
                b = self._parse(env)
                self.pos += 1
                return a + b
            elif op == 'mult':
                a = self._parse(env)
                b = self._parse(env)
                self.pos += 1
                return a * b
            raise ValueError(op)
        self.pos += 1
        if t[0].isdigit() or t[0] == '-':
            return int(t)
        return env[t]

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 1 处循环；首个循环在第 18 行：`while self._peek() != ')':` |
| 分支 | 7 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 5 行 `return self._parse({})`；第 8 行 `return self.toks[self.pos]` |

代码的骨架是“维护 哈希表 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。

## 八、复杂度分析

- **时间**：期望 O(n)，最坏 O(n²)（哈希退化时）
- **空间**：O(n)

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 键是否存在与键值为 0 的区分
- 重复元素计数
- 哈希冲突与最坏复杂度

## 十、算法地图

```mermaid
flowchart LR
    A["读题：Lisp 语法解析"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

