---
title: "770. 基本计算器 IV"
problem_id: "770"
slug: "basic-calculator-iv"
difficulty: "困难"
category: "哈希表"
tags: ["栈", "递归", "哈希表", "数学", "字符串"]
language: "Python 3"
source: "https://leetcode.cn/problems/basic-calculator-iv/"
generated: "2026-12-05"
---

# 770. 基本计算器 IV

> **难度**：困难　**主题**：栈 · 递归 · 哈希表 · 数学 · 字符串　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/basic-calculator-iv/)

## 一、题意与约束

给定一个表达式如 `expression = "e + 8 - a + 5"` 和一个求值映射，如 `{"e": 1}`（给定的形式为 `evalvars = ["e"]` 和 `evalints = [1]`），返回表示简化表达式的标记列表，例如 `["-1*a","14"]`

- 表达式交替使用块和符号，每个块和符号之间有一个空格。

- 块要么是括号中的表达式，要么是变量，要么是非负整数。

- 变量是一个由小写字母组成的字符串（不包括数字）。请注意，变量可以是多个字母，并注意变量从不具有像 `"2x"` 或 `"-x"` 这样的前导系数或一元运算符 。

表达式按通常顺序进行求值：先是括号，然后求乘法，再计算加法和减法。

- 例如，`expression = "1 + 2 * 3"` 的答案是 `["7"]`。

输出格式如下：

- 对于系数非零的每个自变量项，我们按字典排序的顺序将自变量写在一个项中。

- 例如，我们永远不会写像 `“b*a*c”` 这样的项，只写 `“a*b*c”`。

- 项的次数等于被乘的自变量的数目，并计算重复项。我们先写出答案的最大次数项，用字典顺序打破关系，此时忽略词的前导系数。

- 例如，`"a*a*b*c"` 的次数为 4。

- 项的前导系数直接放在左边，用星号将它与变量分隔开(如果存在的话)。前导系数 1 仍然要打印出来。

- 格式良好的一个示例答案是 `["-2*a*a*a", "3*a*a*b", "3*b*b", "4*a", "5*c", "-6"]` 。

- 系数为 `0` 的项（包括常数项）不包括在内。

- 例如，`“0”` 的表达式输出为 `[]` 。

<strong>注意：</strong>你可以假设给定的表达式均有效。所有中间结果都在区间 `[-2³¹, 2³¹- 1]` 内。

<strong>示例 1：</strong>

```
输入：expression = "e + 8 - a + 5", evalvars = ["e"], evalints = [1]
输出：["-1*a","14"]
```

<strong>示例 2：</strong>

```
输入：expression = "e - 8 + temperature - pressure",
evalvars = ["e", "temperature"], evalints = [1, 12]
输出：["-1*pressure","5"]
```

<strong>示例 3：</strong>

```
输入：expression = "(e + 8) * (e - 8)", evalvars = [], evalints = []
输出：["1*e*e","-64"]
```

<strong>提示：</strong>

- `1 <= expression.length <= 250`

- `expression` 由小写英文字母，数字 `'+'`, `'-'`, `'*'`, `'('`, `')'`, `' '` 组成

- `expression` 不包含任何前空格或后空格

- `expression` 中的所有符号都用一个空格隔开

- `0 <= evalvars.length <= 100`

- `1 <= evalvars[i].length <= 20`

- `evalvars[i]` 由小写英文字母组成

- `evalints.length == evalvars.length`

- `-100 <= evalints[i] <= 100`

## 二、思考过程

先抓住题目的对象与目标：**基本计算器 IV**。它被标记为「栈、递归、哈希表、数学」，难度为「困难」。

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
    def basicCalculatorIV(self, expression: str, evalvars: list[str], evalints: list[int]) -> list[str]:
        import re
        env = dict(zip(evalvars, evalints))
        toks = re.findall(r'\d+|[a-z]+|[()+\-*]', expression)
        pos = [0]
        def peek():
            return toks[pos[0]] if pos[0] < len(toks) else None
        def parse_expr():
            poly = parse_term()
            while peek() in ('+', '-'):
                op = toks[pos[0]]; pos[0] += 1
                rhs = parse_term()
                poly = poly_add(poly, rhs) if op == '+' else poly_add(poly, neg(rhs))
            return poly
        def parse_term():
            poly = parse_factor()
            while peek() == '*':
                pos[0] += 1
                poly = poly_mul(poly, parse_factor())
            return poly
        def parse_factor():
            t = toks[pos[0]]; pos[0] += 1
            if t == '(':
                p = parse_expr()
                pos[0] += 1
                return p
            if t.lstrip('-').isdigit():
                return {(): int(t)}
            if t in env:
                return {(): env[t]}
            return {(t,): 1}
        def neg(p):
            return {k: -v for k, v in p.items()}
        def poly_add(p, q):
            r = dict(p)
            for k, v in q.items():
                r[k] = r.get(k, 0) + v
                if r[k] == 0:
                    del r[k]
            return r
        def poly_mul(p, q):
            r = {}
            for k1, v1 in p.items():
                for k2, v2 in q.items():
                    k = tuple(sorted(k1 + k2))
                    r[k] = r.get(k, 0) + v1 * v2
                    if r[k] == 0:
                        del r[k]
            return r
        poly = parse_expr()
        items = sorted(poly.items(), key=lambda kv: (-len(kv[0]), kv[0]))
        out = []
        for k, v in items:
            if v == 0:
                continue
            if not k:
                out.append(str(v))
            else:
                out.append(str(v) + '*' + '*'.join(k))
        return out

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 1 行定义主入口/主体结构 |
| 迭代 | 7 处循环；首个循环在第 11 行：`while peek() in ('+', '-'):` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 8 行 `return toks[pos[0]] if pos[0] < len(toks) else None`；第 15 行 `return poly` |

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
    A["读题：基本计算器 IV"] --> B["抽象：哈希表"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **哈希表** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

