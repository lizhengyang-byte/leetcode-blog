---
title: "LCR 048. 二叉树的序列化与反序列化"
problem_id: "LCR 048"
slug: "h54YBf"
difficulty: "困难"
category: "树与递归"
tags: ["树", "深度优先搜索", "广度优先搜索", "设计", "字符串", "二叉树"]
language: "Python 3"
source: "https://leetcode.cn/problems/h54YBf/"
generated: "2026-12-05"
---

# LCR 048. 二叉树的序列化与反序列化

> **难度**：困难　**主题**：树 · 深度优先搜索 · 广度优先搜索 · 设计 · 字符串 · 二叉树　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/h54YBf/)

## 一、题意与约束

序列化是将一个数据结构或者对象转换为连续的比特位的操作，进而可以将转换后的数据存储在一个文件或者内存中，同时也可以通过网络传输到另一个计算机环境，采取相反方式重构得到原数据。

请设计一个算法来实现二叉树的序列化与反序列化。这里不限定你的序列 / 反序列化算法执行逻辑，只需要保证一个二叉树可以被序列化为一个字符串并且将这个字符串反序列化为原始的树结构。

<strong>示例 1：</strong>

![题面示意图](https://assets.leetcode.com/uploads/2020/09/15/serdeser.jpg)

```
输入：root = [1,2,3,null,null,4,5]
输出：[1,2,3,null,null,4,5]
```

<strong>示例 2：</strong>

```
输入：root = []
输出：[]
```

<strong>示例 3：</strong>

```
输入：root = [1]
输出：[1]
```

<strong>示例 4：</strong>

```
输入：root = [1,2]
输出：[1,2]
```

<strong>提示：</strong>

- 输入输出格式与 LeetCode 目前使用的方式一致，详情请参阅 [LeetCode 序列化二叉树的格式](https://leetcode.cn/faq/#binary-tree)。你并非必须采取这种方式，也可以采用其他的方法解决这个问题。

- 树中结点数在范围 `[0, 10⁴]` 内

- `-1000 <= Node.val <= 1000`

注意：本题与主站 297 题相同：[https://leetcode.cn/problems/serialize-and-deserialize-binary-tree/](https://leetcode.cn/problems/serialize-and-deserialize-binary-tree/)

## 二、思考过程

先抓住题目的对象与目标：**二叉树的序列化与反序列化**。它被标记为「树、深度优先搜索、广度优先搜索、设计」，难度为「困难」。

第一层思考：树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **树与递归**。形式化建模如下：

以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。

![树与递归结构示意图](../assets/diagrams/tree.svg)

*图：子树分解：递归返回值合并为父节点答案。*

## 四、算法设计

1. 定义递归函数返回值
2. 处理空节点
3. 递归子树并合并
4. 返回当前子树答案

## 五、代码实现

```python3

class Codec:
    def serialize(self, root) -> str:
        out = []
        def go(n):
            if n is None:
                out.append('#')
            else:
                out.append(str(n.val))
                go(n.left)
                go(n.right)
        go(root)
        return ','.join(out)
    def deserialize(self, data: str):
        tok = data.split(',')
        idx = [0]
        def go():
            if idx[0] >= len(tok) or tok[idx[0]] == '#':
                idx[0] += 1
                return None
            v = int(tok[idx[0]])
            idx[0] += 1
            node = TreeNode(v)
            node.left = go()
            node.right = go()
            return node
        return go()

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 2 行定义主入口/主体结构 |
| 迭代 | 没有显式循环，逻辑由常数次分支或库函数完成 |
| 分支 | 3 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 以输入容器和少量临时变量为主 |
| 返回 | 第 13 行 `return ','.join(out)`；第 20 行 `return None` |

代码的骨架是“维护 树与递归 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。

## 八、复杂度分析

- **时间**：O(n)（每个节点访问常数次）或 O(n log n)
- **空间**：O(h) 递归栈，h 为树高

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 空节点
- 单节点
- 递归深度与栈溢出

## 十、算法地图

```mermaid
flowchart LR
    A["读题：二叉树的序列化与反序列化"] --> B["抽象：树与递归"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **树与递归** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

