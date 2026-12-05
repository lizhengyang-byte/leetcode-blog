---
title: "LCP 48. 无限棋局"
problem_id: "LCP 48"
slug: "fsa7oZ"
difficulty: "困难"
category: "回溯与搜索"
tags: ["数组", "数学", "枚举", "博弈论"]
language: "Python 3"
source: "https://leetcode.cn/problems/fsa7oZ/"
generated: "2026-12-05"
---

# LCP 48. 无限棋局

> **难度**：困难　**主题**：数组 · 数学 · 枚举 · 博弈论　**代码**：Python 3　[原题链接](https://leetcode.cn/problems/fsa7oZ/)

## 一、题意与约束

小力正在通过残局练习来备战「力扣挑战赛」中的「五子棋」项目，他想请你能帮他预测当前残局的输赢情况。棋盘中的棋子分布信息记录于二维数组 `pieces` 中，其中 `pieces[i] = [x,y,color]` 表示第 `i` 枚棋子的横坐标为 `x`，纵坐标为 `y`，棋子颜色为 `color`(`0` 表示黑棋，`1` 表示白棋)。假如黑棋先行，并且黑棋和白棋都按最优策略落子，请你求出当前棋局在三步（按 **黑、白、黑** 的落子顺序）之内的输赢情况（三步之内先构成同行、列或对角线连续同颜色的至少 5 颗即为获胜）：
- 黑棋胜, 请返回 `"Black"`
- 白棋胜, 请返回 `"White"`
- 仍无胜者, 请返回 `"None"`

**注意：** 
- 和传统的五子棋项目不同，「力扣挑战赛」中的「五子棋」项目 **不存在边界限制**，即可在 **任意位置** 落子；
- 黑棋和白棋均按 3 步内的输赢情况进行最优策略的选择
- 测试数据保证所给棋局目前无胜者；
- 测试数据保证不会存在坐标一样的棋子。

**示例 1：**
> 输入：
> `pieces = [[0,0,1],[1,1,1],[2,2,0]]`
>
> 输出：`"None"`
>
> 解释：无论黑、白棋以何种方式落子，三步以内都不会产生胜者。

**示例 2：**
> 输入：
> `pieces = [[1,2,1],[1,4,1],[1,5,1],[2,1,0],[2,3,0],[2,4,0],[3,2,1],[3,4,0],[4,2,1],[5,2,1]]`
>
> 输出：`"Black"`
>
> 解释：三步之内黑棋必胜，以下是一种可能的落子情况：
>![902b87df29998b1c181146c8fdb3a4b6.gif](https://pic.leetcode.cn/1629800639-KabOfY-902b87df29998b1c181146c8fdb3a4b6.gif){:width="300px"}

**提示：**
- `0 <= pieces.length <= 1000`
- `pieces[i].length = 3`
- `-10^9 <= pieces[i][0], pieces[i][1] <=10^9` 
- `0 <= pieces[i][2] <=1`

## 二、思考过程

先抓住题目的对象与目标：**无限棋局**。它被标记为「数组、数学、枚举、博弈论」，难度为「困难」。

第一层思考：把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。

## 三、数学模型与数学原理

本题归入 **回溯与搜索**。形式化建模如下：

解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。

![回溯与搜索结构示意图](../assets/diagrams/backtrack.svg)

*图：决策树：进入分支、失败撤销、剪枝提前否定。*

## 四、算法设计

1. 确定每层决策
2. 尝试候选并递归
3. 失败撤销
4. 达到目标更新答案/剪枝

## 五、代码实现

```python3
from typing import List
from collections import defaultdict
class Solution:
    def gobang(self, pieces: List[List[int]]) -> str:
        D=[(1,0),(0,1),(1,1),(-1,1)]
        board={(x,y):c for x,y,c in pieces}
        def findLines(color):
            lines=defaultdict(list)
            for x,y,c in pieces:
                if c!=color:continue
                for i,(dx,dy) in enumerate(D):
                    for k in range(3):
                        nx,ny=x-dx*k,y-dy*k;head=(nx,ny,i)
                        if head in lines:continue
                        for _ in range(5):
                            c2=board.get((nx,ny),-1)
                            if c2!=color:
                                if c2>=0 or len(lines[head])>=2:
                                    lines[head].clear();break
                                lines[head].append((nx,ny))
                            nx,ny=nx+dx,ny+dy
            res=[[] for _ in range(3)]
            for v in lines.values():
                if len(v):res[len(v)].append(v)
            return res
        black=findLines(0)
        if len(black[1])>0:return "Black"
        white=findLines(1)
        positions=set(line[0] for line in white[1])
        if len(positions)>1:return "White"
        if len(positions)==1:
            x,y=positions.pop();pieces.append([x,y,0]);board[(x,y)]=0
            black=findLines(0)
            positions=set(line[0] for line in black[1])
            return "Black" if len(positions)>1 else "None"
        pairs=set((pair[0],pair[1]) for pair in black[2])
        positions=set()
        for p1,p2 in pairs:
            if p1 in positions or p2 in positions:return "Black"
            positions.add(p1);positions.add(p2)
        return "None"

```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
| 入口 | 第 3 行定义主入口/主体结构 |
| 迭代 | 11 处循环；首个循环在第 6 行：`board={(x,y):c for x,y,c in pieces}` |
| 分支 | 10 处条件判断；用于处理边界、命中或状态转移 |
| 数据结构 | 哈希容器去重/索引 |
| 返回 | 第 25 行 `return res`；第 27 行 `if len(black[1])>0:return "Black"` |

代码的骨架是“维护 回溯与搜索 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。

## 八、复杂度分析

- **时间**：O(搜索树节点数)，最坏指数级；需靠剪枝控制
- **空间**：O(递归深度) 及状态存储

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

- 撤销是否完整
- 重复分支剪枝
- 递归终止条件

## 十、算法地图

```mermaid
flowchart LR
    A["读题：无限棋局"] --> B["抽象：回溯与搜索"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```

## 十一、小结

- 先识别 **回溯与搜索** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。


## 十二、深读：从会写到写对

这道题适合作为 **回溯与搜索** 的迁移训练。深读要写出“解空间树”的三个量：分支因子、深度、可行叶比例。剪枝不是玄学，而是证明某棵子树的所有叶子都不满足约束。撤销必须与选择严格对称，否则状态会被上一层污染。

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
