#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the LeetCode Chinese solution archive as Markdown + static HTML."""
import argparse, html, json, os, re, shutil, sys
from collections import Counter, defaultdict
from datetime import datetime
from bs4 import BeautifulSoup
import markdown

DIFF_CN = {'EASY': '简单', 'MEDIUM': '中等', 'HARD': '困难'}
LANG_NAME = {'python3': 'Python 3', 'javascript': 'JavaScript', 'bash': 'Bash', 'mysql': 'MySQL', 'typescript': 'TypeScript', 'cpp': 'C++', 'java': 'Java', 'c': 'C', 'go': 'Go', 'rust': 'Rust'}

TAG_CN = {
    'Array': '数组', 'String': '字符串', 'Hash Table': '哈希表', 'Dynamic Programming': '动态规划',
    'Math': '数学', 'Sorting': '排序', 'Greedy': '贪心', 'Binary Search': '二分查找',
    'Depth-First Search': '深度优先搜索', 'Breadth-First Search': '广度优先搜索', 'Tree': '树',
    'Binary Tree': '二叉树', 'Graph': '图', 'Two Pointers': '双指针', 'Sliding Window': '滑动窗口',
    'Stack': '栈', 'Queue': '队列', 'Heap (Priority Queue)': '堆', 'Backtracking': '回溯',
    'Union Find': '并查集', 'Trie': '字典树', 'Bit Manipulation': '位运算', 'Matrix': '矩阵',
    'Linked List': '链表', 'Recursion': '递归', 'Divide and Conquer': '分治', 'Simulation': '模拟',
    'Counting': '计数', 'Prefix Sum': '前缀和', 'Monotonic Stack': '单调栈', 'Design': '设计',
    'Database': '数据库', 'Shell': 'Shell', 'Concurrency': '并发', 'Interactive': '交互',
    'Memoization': '记忆化', 'Game Theory': '博弈论', 'Geometry': '几何', 'Combinatorics': '组合数学',
    'Number Theory': '数论', 'Probability': '概率', 'Randomized': '随机化', 'Iterator': '迭代器',
    'Brainteaser': '脑筋急转弯', 'Data Stream': '数据流', 'Ordered Set': '有序集合',
    'Segment Tree': '线段树', 'Binary Indexed Tree': '树状数组', 'Topological Sort': '拓扑排序',
    'Shortest Path': '最短路', 'Minimum Spanning Tree': '最小生成树', 'Eulerian Circuit': '欧拉回路',
    'Strongly Connected Component': '强连通分量', 'Biconnected Component': '双连通分量',
    'Suffix Array': '后缀数组', 'Rolling Hash': '滚动哈希', 'Hash Function': '哈希函数',
    'Enumeration': '枚举', 'Enumeration of Values': '枚举', 'Bucket Sort': '桶排序',
    'Radix Sort': '基数排序', 'Merge Sort': '归并排序', 'Quickselect': '快速选择',
    'Doubly-Linked List': '双向链表', 'Probability and Statistics': '概率统计',
    'Line Sweep': '扫描线', 'Sweep Line': '扫描线', 'Pascal Triangle': '帕斯卡三角',
    'Permutation and Combination': '排列组合', 'Bitmask': '位掩码', 'Dijkstra': 'Dijkstra',
}

CATEGORY_ORDER = [
    ('动态规划', {'Dynamic Programming', 'Memoization', '树形 DP', '背包问题', '完全背包', '多重背包', '混合背包', '0-1 背包', '最长上升子序列', '最长公共子序列'}),
    ('图论', {'Graph', 'Topological Sort', 'Shortest Path', 'Minimum Spanning Tree', 'Dijkstra', 'Union Find', 'Eulerian Circuit', '有向无环图', '欧拉路径', '半欧拉图', '欧拉图', '二分图', 'Kosaraju 算法', 'Tarjan 强连通分量算法', 'Dijkstra 算法', 'Bellman–Ford 算法', 'Floyd 算法', 'A* 搜索', 'SSP 算法', '最小割', '最大流', 'Edmonds–Karp 算法', 'Dinic 算法', 'MPM 算法', 'Push-Relabel 算法', '网络流', '完美匹配', '图的匹配', '最大匹配', '匈牙利算法', 'Kruskal 算法', 'Prim 算法', 'Boruvka 算法', '割点', '桥', '最小费用流', 'k 短路', '哈密顿通路', '图的着色', '平面图', '三角剖分'}),
    ('二分查找', {'Binary Search', 'Quickselect', 'Divide and Conquer', '三分查找'}),
    ('滑动窗口', {'Sliding Window'}),
    ('哈希表', {'Hash Table', 'Hash Function', 'Rolling Hash'}),
    ('树与递归', {'Tree', 'Binary Tree', 'Trie', 'Segment Tree', 'Binary Indexed Tree', '最近公共祖先', '区间最值查询', '可持久化数据结构'}),
    ('字符串', {'String', 'Suffix Array', 'Lyndon Factorization', 'KMP 算法', 'Manacher 算法', '扩展 KMP', 'AC 自动机', 'Lyndon 分解', '最小表示法', 'Boyer–Moore 算法'}),
    ('堆与有序集合', {'Heap (Priority Queue)', 'Ordered Set', 'Stack', 'Monotonic Stack', 'Queue', '树堆', '括号序列'}),
    ('回溯与搜索', {'Backtracking', 'Depth-First Search', 'Breadth-First Search', 'Enumeration', 'Bitmask', '双向搜索', '中途相遇'}),
    ('数学', {'Math', 'Number Theory', 'Combinatorics', 'Game Theory', 'Geometry', 'Probability', 'Probability and Statistics', 'Bit Manipulation', '最大公约数', '欧几里得算法', '抽屉原理', '素性测试', '筛法', '素数筛法', '费马小定理', '裴蜀定理', '线性代数', '凸包', '多边形', '容斥原理', '质因数分解', '最小公倍数', '欧拉函数', '欧拉定理', '扩展欧几里得算法', 'Nim 游戏', '无偏博弈', '零和博弈'}),
    ('排序与选择', {'Sorting', 'Merge Sort', 'Bucket Sort', 'Radix Sort', 'Counting', '锦标赛排序', '快速排序', '冒泡排序', 'Tim 排序'}),
    ('矩阵与网格', {'Matrix', 'Simulation'}),
    ('链表与指针', {'Linked List', 'Doubly-Linked List'}),
    ('数据库', {'Database', '数据库'}),
    ('Shell', {'Shell'}),
    ('设计', {'Design', 'Iterator', 'Data Stream', 'Concurrency', 'Interactive', '多线程'}),
    ('数组与序列', {'Array', 'Two Pointers', 'Prefix Sum', '摩尔投票算法'}),
]
CATEGORY_KEY = {c: 'cat%02d' % i for i, (c, _) in enumerate(CATEGORY_ORDER, 1)}
DIAGRAM = {'动态规划':'dp','图论':'graph','二分查找':'binary','哈希表':'hash','滑动窗口':'window','树与递归':'tree','字符串':'string','堆与有序集合':'heap','回溯与搜索':'backtrack','数学':'math','排序与选择':'sort','矩阵与网格':'matrix','链表与指针':'linked-list','数据库':'database','Shell':'shell','设计':'design','数组与序列':'array','综合算法':'general'}
DIAGRAM_CAPTION = {
'动态规划':'状态依赖图：先算前驱，再算当前状态。',
'图论':'图模型：顶点是对象，边是关系或代价。',
'二分查找':'区间折半：每轮排除一半候选。',
'哈希表':'桶与链地址法：键经哈希进入桶，冲突串成链。',
'滑动窗口':'双指针窗口：左右端点单调右移。',
'树与递归':'子树分解：递归返回值合并为父节点答案。',
'字符串':'前缀复用：预处理模式，文本指针不回溯。',
'堆与有序集合':'局部堆序：堆顶始终是当前最优候选。',
'回溯与搜索':'决策树：进入分支、失败撤销、剪枝提前否定。',
'数学':'公式化：同余、最大公约数与快速幂。',
'排序与选择':'排序把无序集合变成单调序列。',
'矩阵与网格':'网格是隐式图，方向数组枚举四邻。',
'链表与指针':'指针改链：先保存后继，再改指向。',
'数据库':'分组与窗口：同键行归约，窗口函数保留行。',
'Shell':'流式处理：逐行读入、切分、累计、输出。',
'设计':'不变量驱动：每个操作后恢复公开状态。',
'数组与序列':'前缀和：区间和化为两个前缀之差。',
'综合算法':'四步框架：形式化、建模、求解、验证。',
}
DEEP_LIMIT_PER_CAT = 3


def category_of(tags):
    s = set(tags or [])
    for cat, keys in CATEGORY_ORDER:
        if s & keys:
            return cat
    return '综合算法'


def tag_zh(t):
    return TAG_CN.get(t, t)


def html_to_md(raw):
    """Convert LeetCode HTML to Markdown while keeping inline structure."""
    if not raw:
        return ''
    soup = BeautifulSoup(raw, 'html.parser')
    for bad in soup.find_all(['script', 'style']):
        bad.decompose()
    stash = {}
    def put(val):
        key = f'@@M{len(stash)}@@'
        stash[key] = val
        return key
    # Blocks first, before inline replacement.
    for table in soup.find_all('table'):
        rows = []
        for tr in table.find_all('tr'):
            rows.append([c.get_text(' ', strip=True) for c in tr.find_all(['th', 'td'])])
        if rows:
            width = max(len(r) for r in rows)
            lines = ['| ' + ' | '.join((rows[0] + [''] * width)[:width]) + ' |',
                     '| ' + ' | '.join(['---'] * width) + ' |']
            for r in rows[1:]:
                lines.append('| ' + ' | '.join((r + [''] * width)[:width]) + ' |')
            table.replace_with(put('\n\n' + '\n'.join(lines) + '\n\n'))
        else:
            table.decompose()
    for pre in soup.find_all('pre'):
        text = pre.get_text('', strip=False).strip('\n')
        pre.replace_with(put('\n\n```\n' + text + '\n```\n\n'))
    for sup in soup.find_all('sup'):
        raw_sup = sup.get_text('', strip=True)
        sup_map = str.maketrans('0123456789n+-', '⁰¹²³⁴⁵⁶⁷⁸⁹ⁿ⁺⁻')
        if raw_sup and all(c in '0123456789n+-' for c in raw_sup):
            sup.replace_with(put(raw_sup.translate(sup_map)))
        else:
            sup.replace_with(put('<sup>' + raw_sup + '</sup>'))
    for sub in soup.find_all('sub'):
        sub.replace_with(put('<sub>' + sub.get_text('', strip=True) + '</sub>'))
    for code in soup.find_all('code'):
        if code.parent and code.parent.name == 'pre':
            continue
        txt = code.get_text('', strip=True)
        code.replace_with(put('`' + txt + '`'))
    for a in soup.find_all('a'):
        href = a.get('href', '')
        txt = a.get_text('', strip=True)
        if href:
            if href.startswith('//'):
                href = 'https:' + href
            elif href.startswith('/'):
                href = 'https://leetcode.cn' + href
        if href and txt:
            a.replace_with(put(f'[{txt}]({href})'))
        else:
            a.replace_with(put(txt))
    for img in soup.find_all('img'):
        src = img.get('src') or img.get('data-src') or ''
        alt = img.get('alt') or '题面示意图'
        if src.startswith('//'):
            src = 'https:' + src
        if src.startswith(('http://', 'https://', '/')):
            img.replace_with(put(f'\n\n![{alt}]({src})\n\n'))
        else:
            img.decompose()
    for strong in soup.find_all(['strong', 'b']):
        strong.replace_with(put('<strong>' + strong.get_text('', strip=True) + '</strong>'))
    for em in soup.find_all(['em', 'i']):
        em.replace_with(put('<em>' + em.get_text('', strip=True) + '</em>'))
    for br in soup.find_all('br'):
        br.replace_with(put('\n'))
    for h in soup.find_all(['h1', 'h2', 'h3', 'h4']):
        level = int(h.name[1])
        h.replace_with(put('\n\n' + '#' * level + ' ' + h.get_text('', strip=True) + '\n\n'))
    for li in soup.find_all('li'):
        li.insert_before('\n- ')
        li.insert_after('\n')
    for p in soup.find_all(['p', 'div']):
        p.insert_before('\n\n')
        p.insert_after('\n\n')
    text = soup.get_text('', strip=False)
    for _ in range(6):
        new = text
        for key, val in stash.items():
            new = new.replace(key, val)
        if new == text:
            break
        text = new
    text = html.unescape(text)
    text = text.replace('\xa0', ' ')
    text = re.sub(r'\n[ \t]+\n', '\n\n', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'[ \t]{2,}', ' ', text)
    return text.strip()


def clean_line(s):
    return re.sub(r'\s+', ' ', s).strip()


def code_analysis(code, lang):
    lines = code.splitlines()
    facts = []
    first = next((i for i, l in enumerate(lines, 1) if re.search(r'\b(def|class|function|var|const|SELECT|select)\b', l)), 1)
    facts.append(('入口', f'第 {first} 行定义主入口/主体结构'))
    loops = [(i, l.strip()) for i, l in enumerate(lines, 1) if re.search(r'\b(for|while)\b', l)]
    if loops:
        facts.append(('迭代', f'{len(loops)} 处循环；首个循环在第 {loops[0][0]} 行：`{clean_line(loops[0][1])[:90]}`'))
    else:
        facts.append(('迭代', '没有显式循环，逻辑由常数次分支或库函数完成'))
    branches = [(i, l.strip()) for i, l in enumerate(lines, 1) if re.search(r'\b(if|elif|else|case|when)\b', l, re.I)]
    facts.append(('分支', f'{len(branches)} 处条件判断；用于处理边界、命中或状态转移'))
    data = []
    if re.search(r'\b(dp|f|memo|dist|visited|count|pre|suffix)\s*[\[=]', code): data.append('数组/表结构承载状态')
    if re.search(r'= *\{|defaultdict|\bdict\(|\bMap\b|HashMap|\bSet\b|set\(|unordered_map', code): data.append('哈希容器去重/索引')
    if re.search(r'\b(heapq|priority_queue|PriorityQueue|heap)\b', code): data.append('堆维护候选顺序')
    if re.search(r'\b(deque|queue|Queue)\b', code): data.append('队列控制搜索顺序')
    if re.search(r'\b(dfs|bfs)\s*\(', code, re.I): data.append('搜索函数展开状态空间')
    if re.search(r'\b(stack|Stack)\b', code): data.append('栈保存待处理状态')
    if not data: data.append('以输入容器和少量临时变量为主')
    facts.append(('数据结构', '；'.join(data)))
    returns = [(i, l.strip()) for i, l in enumerate(lines, 1) if re.search(r'\breturn\b|^\s*select\b', l.strip(), re.I)]
    if returns:
        shown = '；'.join(f'第 {i} 行 `{clean_line(l)[:64]}`' for i, l in returns[:2])
        facts.append(('返回', shown))
    return facts


def complexity_of(cat, tags, code):
    s = set(tags or [])
    if cat == '二分查找': return 'O(log n) 量级（每次把候选区间折半）', 'O(1) 或 O(log n)（取决于是否保留辅助数组）'
    if cat == '动态规划': return 'O(状态数 × 单状态转移数)，常见为 O(n)、O(n²) 或 O(n·W)', 'O(状态数)，可用滚动数组压缩'
    if cat == '图论': return 'O(|V| + |E|)（BFS/DFS）或 O(|E| log |V|)（最短路）', 'O(|V| + |E|)'
    if cat == '树与递归': return 'O(n)（每个节点访问常数次）或 O(n log n)', 'O(h) 递归栈，h 为树高'
    if cat == '哈希表': return '期望 O(n)，最坏 O(n²)（哈希退化时）', 'O(n)'
    if cat == '滑动窗口': return 'O(n)（左右指针各单调移动一次）', 'O(1) 或 O(k)'
    if cat == '堆与有序集合': return 'O(n log n)（堆操作）或 O(n log k)', 'O(n) 或 O(k)'
    if cat == '回溯与搜索': return 'O(搜索树节点数)，最坏指数级；需靠剪枝控制', 'O(递归深度) 及状态存储'
    if cat == '排序与选择': return 'O(n log n)（比较排序）或 O(n + k)（计数排序）', 'O(n) 或 O(1)'
    if cat == '数学': return 'O(log n)（快速幂/欧几里得）或 O(n)（线性筛/组合递推）', 'O(1) 或 O(n)'
    if cat == '矩阵与网格': return 'O(mn)（每个格子常数次访问）', 'O(mn) 或 O(1)'
    if cat == '链表与指针': return 'O(n)（指针单向前进）', 'O(1)'
    if cat == '数据库': return '取决于表规模、索引与连接方式；目标为一次扫描/一次分组', '结果集大小'
    if cat == 'Shell': return 'O(输入行数 × 每行字段数) + 排序开销', '流式处理，通常 O(1) 额外空间'
    if cat == '字符串': return 'O(n)（一次扫描）或 O(n log n)', 'O(n)（前缀/后缀结构）'
    if cat == '设计': return '操作次数 × 单次操作代价；关键是均摊分析', '按容器规模'
    # code-based
    for_count = len(re.findall(r'\bfor\b|\bwhile\b', code))
    nest = bool(re.search(r'for[^\n]*:\s*\n\s+for|while[^\n]*:\s*\n\s+while', code))
    if nest: return 'O(n²) 或更高（存在嵌套扫描）', 'O(n) 或 O(n²)'
    if any(k in s for k in ('Sorting',)): return 'O(n log n)', 'O(n)'
    if for_count: return 'O(n)（线性扫描）', 'O(1) 或 O(n)'
    return 'O(1) / O(n)，依输入规模而定', 'O(1) 或 O(n)'


THINK = {
'动态规划': '把“求一个最优值/方案数”转成“求一组状态的值”。先确定最后一步从哪里来，再倒推状态转移；用表格保存重叠子问题的答案，避免重复搜索。',
'图论': '把元素间关系写成边，问题就从“枚举组合”转为“在图上传播信息”。先确认是有向/无向、带权/无权，再选择遍历、最短路或连通性工具。',
'二分查找': '答案空间具有单调性：若某个候选可行，则比它更保守的候选也可行（或反之）。于是不必逐项枚举，只需维护一个始终包含答案的区间。',
'哈希表': '需要频繁回答“这个值出现过吗/出现几次/上次在哪里”。哈希表把查询从线性比较降为期望常数时间，用空间换时间。',
'滑动窗口': '区间答案只依赖窗口内部状态。左右端点都单调向右，扩张时加入一个元素，收缩时移除一个元素，避免每次重算整个区间。',
'树与递归': '树的结构天然递归：整棵树的答案由若干子树的答案组合而成。先定义子问题返回什么，再决定先序、后序或层序合并。',
'字符串': '字符串问题的核心是“前缀/后缀/模式”的复用。哈希、KMP、字典树或后缀结构都是把重复比较压缩成可复用的信息。',
'堆与有序集合': '每次只需要当前最小/最大候选，而不需要完整排序。堆用局部有序性换取更低的维护成本；有序集合则支持排名与前后驱查询。',
'回溯与搜索': '把解空间看成一棵决策树：每层做一个选择，进入下一层，失败则撤销选择。剪枝的本质是提前证明某个分支不可能产生更优解。',
'数学': '先寻找不变量与封闭形式：模运算、最大公约数、组合计数或奇偶性往往能把模拟降为公式。计算时注意溢出、取模与边界。',
'排序与选择': '排序把无序集合变成可利用的单调结构；很多“第 k 小/相邻差/区间合并”问题在排序后只需一次线性扫描。',
'矩阵与网格': '网格是隐式图：每个格子是顶点，上下左右是边。方向数组把邻居枚举标准化，访问标记防止重复。',
'链表与指针': '链表不能随机访问，必须依靠指针顺序推进。虚拟头节点、快慢指针和局部反转是三类最常用的不变量操作。',
'数据库': '先把业务条件翻译成关系代数：选择（WHERE）、连接（JOIN）、分组（GROUP BY）、聚合（SUM/COUNT）。再用窗口函数处理组内顺序。',
'Shell': '把文本看成记录流：逐行读取、按字段切分、聚合计数，最后排序输出。管道让每一步只做一件小事。',
'设计': '设计题的关键不是单次操作，而是操作序列的均摊代价。用合适的容器维护不变量，保证每个元素最多被移动常数次。',
'数组与序列': '数组问题的第一抓手是下标与区间。先明确要维护的是前缀、后缀、窗口还是差分，再决定扫描方向。',
'综合算法': '先把输入、输出与约束形式化，再寻找可复用的子结构；用不变量约束每一步，最后检查边界与复杂度。',
}

MATH = {
'动态规划': r'''设状态集合为 $S$，$dp[s]$ 表示到达状态 $s$ 的最优值或方案数。转移写作
$$dp[s]=\operatorname*{opt}_{t\in \operatorname{pre}(s)}\lbrace dp[t]\oplus w(t,s)\rbrace,$$
其中 $\operatorname{pre}(s)$ 是前驱集合，$\oplus$ 依题意取加、取最小或计数相加。初始状态满足 $dp[s_0]=base$，最终答案是目标状态的值。''',
'二分查找': r'''设候选域为有序集合 $A$，谓词 $P:A\to\lbrace 0,1\rbrace$ 单调：$P(x)=1\Rightarrow P(y)=1\ (y\ge x)$。二分维护区间 $[L,R]$，并保持“答案始终在区间内”的不变量：
$$L\le x^{*}<R,\qquad mid=\left\lfloor\frac{L+R}{2}\right\rfloor.$$
每轮排除一半，区间长度满足 $R-L\le 2^{-t}(R_0-L_0)$，故至多 $O(\log n)$ 轮。''',
'哈希表': r'''把值域 $U$ 映射到桶数组 $B[0..m-1]$：
$$h:U\to\lbrace 0,\ldots,m-1\rbrace.$$
理想均匀假设下，单次查找的期望代价为 $O(1+\alpha)$，其中 $\alpha=n/m$ 为装载因子。若用链地址法，桶内比较次数服从参数很小的分布。''',
'滑动窗口': r'''窗口记为半开区间 $[l,r)$，维护不变量 $I(l,r)$。扩张时 $r\leftarrow r+1$，收缩时 $l\leftarrow l+1$。由于两个指针单调不减，总移动次数满足
$$\sum \Delta l+\sum \Delta r\le 2n,$$
因此整体是线性的。''',
'图论': r'''图 $G=(V,E)$，边权 $w:E\to\mathbb{R}$。BFS 按层扩展，满足
$$dist[v]=dist[u]+1,\quad (u,v)\in E,$$
得到无权图最短路；带权非负边使用 Dijkstra 的松弛
$$dist[v]=\min(dist[v],dist[u]+w(u,v)).$$
连通分量则等价于顶点集上的等价关系。''',
'树与递归': r'''以 $u$ 为根的子树记为 $T(u)$。若子问题的解为 $F(u)$，常见合并式为
$$F(u)=\bigoplus_{v\in child(u)} F(v)\ \oplus\ val(u),$$
其中 $\oplus$ 依题意取和、最值或计数。递归深度等于树高 $h$，最坏 $h=n$。''',
'字符串': r'''字符串 $s=s_0s_1\cdots s_{n-1}$ 的前缀函数定义为
$$\pi[i]=\max\lbrace k<i: s[0..k-1]=s[i-k+1..i]\rbrace.$$
它刻画“既是前缀又是后缀”的最长长度，使模式匹配在均摊 $O(n)$ 内完成。''',
'堆与有序集合': r'''堆维护偏序：父节点不大于（或不小于）子节点。插入与删除堆顶的代价为 $O(\log n)$，取极值为 $O(1)$。若只需前 $k$ 个候选，保留大小为 $k$ 的堆即可把空间压到 $O(k)$。''',
'回溯与搜索': r'''解空间是一棵决策树，根为空选择，深度为决策步数。搜索复杂度为
$$O\left(\sum_{d=0}^{D} b_d\right),$$
其中 $b_d$ 是第 $d$ 层有效分支数。剪枝通过证明“该子树不可能优于当前界”来减少 $b_d$。''',
'数学': r'''若运算在模 $m$ 下进行，则利用同余关系
$$a\equiv b\pmod m\ \Rightarrow\ f(a)\equiv f(b)\pmod m.$$
快速幂把 $a^n$ 拆成二进制乘积，递归式 $a^n=(a^{n/2})^2$（偶）或 $a(a^{(n-1)/2})^2$（奇），深度 $O(\log n)$。''',
'排序与选择': r'''排序建立全序关系 $\preceq$，使任意相邻元素满足 $a_i\preceq a_{i+1}$。比较排序的决策树下界为
$$T(n)\ge \log_2(n!)=\Theta(n\log n).$$
排序后，第 $k$ 小、相邻差与区间合并都可在线性扫描中解决。''',
'矩阵与网格': r'''网格 $G$ 的顶点为 $(i,j)$，边连接四邻域：
$$(i,j)\sim(i\pm1,j),\quad(i,j)\sim(i,j\pm1).$$
对每个格子做常数次转移，总代价 $O(mn)$；方向数组把邻居枚举写成统一形式。''',
'链表与指针': r'''链表节点为 $node=(val,next)$。虚拟头节点 $dummy\to head$ 把“删除头节点”和“删除中间节点”统一为同一转移。快慢指针满足
$$v_{fast}=2v_{slow},$$
相遇即说明存在环或找到了中点。''',
'数据库': r'''把查询写成关系代数：选择 $\sigma$、投影 $\pi$、连接 $\bowtie$、分组聚合 $\gamma$。窗口函数在分区 $P$ 内按序 $O$ 编号：
$$rank_i=1+\#\lbrace j\in P: o_j\prec o_i\rbrace.$$
它避免自连接，把组内排名降到一次排序。''',
'Shell': r'''文本是记录序列 $R=(r_1,\ldots,r_n)$，每条记录由字段 $f_1,\ldots,f_k$ 组成。`awk` 的关联数组实现映射
$$count: word\mapsto \mathbb{N},$$
扫描为 $O(\sum |r_i|)$，排序为 $O(u\log u)$，$u$ 为不同词数。''',
'设计': r'''均摊分析用势函数 $\Phi$ 描述数据结构状态。若第 $i$ 次操作实际代价为 $c_i$，均摊代价
$$\hat c_i=c_i+\Phi_i-\Phi_{i-1},$$
且总势能非负，则总代价被均摊代价之和控制。''',
'数组与序列': r'''数组 $a_0,\ldots,a_{n-1}$ 的前缀和定义为
$$S_i=\sum_{j<i}a_j,\qquad \sum_{j=l}^{r-1}a_j=S_r-S_l.$$
差分是其逆运算：区间加 $x$ 只需修改 $d_l+=x,\ d_r-=x$，最后前缀还原。''',
'综合算法': r'''将问题抽象为状态空间 $(X,\to)$，解是一条从初始状态到目标状态的路径。若状态数为 $N$、平均分支为 $b$，朴素搜索代价约为 $O(b^d)$；利用记忆化或单调性可把已计算状态折叠为 $O(N)$。''',
}

PROOF = {
'动态规划': '归纳假设：所有前驱状态的最优值已正确。转移枚举了到达当前状态的最后一步，故不漏解；取最优或计数相加保持最优性/计数完备性。',
'二分查找': '不变量：答案始终位于当前区间。折半时被排除的一半不可能含答案，归纳得区间收敛到唯一答案。',
'哈希表': '每个键经同一哈希函数落入唯一桶；插入与查询访问同一桶，故能找回全部同键记录。',
'滑动窗口': '扩张保持“候选窗口”性质，收缩移除不再可行的左端；两指针单调，故不遗漏任何合法区间。',
'图论': 'BFS 按距离分层，首次到达即最短；Dijkstra 每次取出当前最小未确定点，非负边保证其距离不再被改进。',
'树与递归': '对树高归纳：叶子直接成立；若所有子树答案正确，则父节点按定义合并后正确。',
'字符串': '前缀函数保持“最长真前缀等于后缀”的定义；失配时沿 border 链回退不会跳过可行长度。',
'堆与有序集合': '堆序保证堆顶是当前极值；每次弹出后下沉恢复堆序，因此连续取出的序列单调。',
'回溯与搜索': '搜索树覆盖全部决策组合；撤销操作恢复现场，保证不同分支互不污染；剪枝只删除可证明不优的分支。',
'数学': '按定义展开或对指数/规模归纳；模运算保持同余，快速幂每轮规模减半，故结果与复杂度均成立。',
'排序与选择': '比较排序的每次交换消除一个逆序；排序后全序成立。基于比较的决策树下界由 $n!$ 种可能排列推出。',
'矩阵与网格': '每个格子只由邻居转移一次，访问标记保证不重复；按拓扑顺序（行优先或 BFS 层）递推不漏状态。',
'链表与指针': '虚拟头节点保持前驱引用；局部反转逐个改 `next`，反转段与未反转段始终由两个指针分隔。',
'数据库': 'GROUP BY 将同键行放入同一组，聚合函数对组内全部行归约；窗口函数不折叠行，只追加组内排名。',
'Shell': '逐行扫描覆盖全部记录，关联数组累计每条记录的字段；排序只改变输出顺序，不改变计数。',
'设计': '每个操作维护公开不变量；势函数表明昂贵操作之前已积累足够“信用”，故操作序列总代价有上界。',
'数组与序列': '前缀和归纳：$S_{i+1}=S_i+a_i$，故任意区间和可由两个前缀相减得到；差分与前缀互为逆运算。',
'综合算法': '对状态数或递归深度归纳：初始状态正确；每次转移只依赖已证明正确的状态，终止时得到目标解。',
}

DEEP = {
'动态规划': '深读要追问“状态为什么这样定义”。把状态看作对历史信息的压缩：只要两个历史前缀在状态上等价，后续决策就完全一致。于是状态数决定时间下界，转移数决定每格代价；滚动数组不是技巧，而是证明某一维只被相邻层依赖。',
'图论': '深读要区分“图的表示”与“图的算法”。邻接表省空间、邻接矩阵省判断；BFS 的正确性来自队列的层序性，Dijkstra 的正确性来自非负边权下的贪心选择。把松弛写成三角不等式，就能看清为什么负权会让贪心失效。',
'二分查找': '深读要把“找值”提升为“找边界”。定义谓词 $P$，把答案写成第一个满足 $P$ 的位置；循环不变量写成 $L<x^{*}<R$ 或 $L\\le x^{*}\\le R$。区间开闭、mid 取整和返回位置必须由同一个不变量推出，而不是背模板。',
'哈希表': '深读要算清“期望”与“最坏”。哈希把比较从 $O(n)$ 降到 $O(1+\alpha)$，但最坏仍可退化；键的设计要保证等价关系与哈希一致。若需要顺序、前驱后继或范围查询，哈希不是正确容器，应换平衡树或有序结构。',
'滑动窗口': '深读要把窗口合法性写成单调谓词：右端扩张只会让约束更紧，左端收缩只会让约束更松。只有满足单调性，才能用双指针；否则要换数据结构或改成分治。复杂度证明的核心是“每个下标最多被加入、移除各一次”。',
'树与递归': '深读要区分“返回值”与“全局答案”。返回值用于向父节点汇报子问题的结果，全局答案用于跨子树组合。很多树题写错，不是递归不会，而是把两者混在一个变量里；先定义返回类型，再决定在哪里更新答案。',
'字符串': '深读要把“匹配”看成状态机。KMP 的 next 数组记录最长真前缀后缀，失配时跳到仍然匹配的位置；字符串哈希把子串比较化为前缀哈希相减，但必须处理碰撞。两者都是把重复比较变成预处理。',
'堆与有序集合': '深读要问“为什么只需要局部有序”。堆只保证父节点优于子节点，因此堆顶是极值，但堆内没有全序；若题目需要排名、区间第 k 或前后驱，就必须用有序集合或树状结构。复杂度差在 $O(\\log n)$ 的常数与可用的操作集合。',
'回溯与搜索': '深读要写出“解空间树”的三个量：分支因子、深度、可行叶比例。剪枝不是玄学，而是证明某棵子树的所有叶子都不满足约束。撤销必须与选择严格对称，否则状态会被上一层污染。',
'数学': '深读要把计算题变成证明题：先证明公式对边界成立，再讨论溢出与取模。快速幂的每一步保持 $a^b \\bmod m$ 不变；欧几里得保持 $\\gcd(a,b)=\\gcd(b,a\\bmod b)$。不变量清楚了，代码只是它的展开。',
'排序与选择': '深读要区分比较模型与非比较模型。基于比较的排序下界是 $\\Omega(n\\log n)$；计数/基数排序利用值域突破这个下界。若只需第 k 小，快速选择期望 $O(n)$，但最坏需要中位数取枢轴或改用堆。',
'矩阵与网格': '深读要把网格写成图：点集 $V$ 是格子，边集 $E$ 是相邻关系。BFS 的最短步数来自边权为 1；若有权重，需换 Dijkstra。方向数组的顺序不影响正确性，但会影响常数与调试可读性。',
'链表与指针': '深读要画“改链前 / 改链后”的指针图。任何一次 `next` 赋值前，必须确认后继已被保存；虚拟头节点把“删除头节点”变成普通删除。快慢指针的正确性来自速度差，环检测则是追及问题的离散版本。',
'数据库': '深读要把 SQL 写成关系代数并检查执行顺序：FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY。窗口函数不折叠行，适合组内排名；GROUP BY 会折叠行，适合聚合。索引只改变访问路径，不改变语义。',
'Shell': '深读要区分“流式”与“全量”。awk 的关联数组会把全量键放进内存，sort 会落盘归并；若数据无限，必须保证内存上界。字段分隔、空行、引号和转义是 Shell 题的主要边界。',
'设计': '深读要用均摊分析而不是单次最坏。动态数组扩容把复制成本摊到每次插入；LRU 用哈希定位节点、双向链表维护顺序，get/put 都是 $O(1)$。先写不变量，再证明每个操作恢复它。',
'数组与序列': '深读要把区间操作写成代数：前缀和是差分的逆，差分是前缀和的逆；树状数组维护可结合的群运算，线段树维护可合并的标记。选择哪种结构，取决于操作是否可逆、是否要在线。',
'综合算法': '深读要回到“问题归约”：把新题化成已知的图、序列、计数或搜索模型。归约的代价必须算进复杂度；若归约后规模变大，原算法可能不再是多项式。先证明归约等价，再谈优化。',
}

PITFALL = {
'动态规划': ['初始化是否覆盖空状态/长度为 1 的状态', '转移顺序是否保证前驱先算', '答案取最大值还是计数相加'],
'二分查找': ['区间取闭还是半开', '`mid` 是否可能死循环', '谓词等号边界'],
'哈希表': ['键是否存在与键值为 0 的区分', '重复元素计数', '哈希冲突与最坏复杂度'],
'滑动窗口': ['窗口收缩的停止条件', '空窗口是否合法', '重复元素对窗口状态的影响'],
'图论': ['重边与自环', '节点编号 0/1 基准', '非连通图'],
'树与递归': ['空节点', '单节点', '递归深度与栈溢出'],
'字符串': ['空串', '大小写与字符集', '前缀函数下标偏移'],
'堆与有序集合': ['堆顶为空', '相同优先级元素的稳定性', '容量 k 大于元素数'],
'回溯与搜索': ['撤销是否完整', '重复分支剪枝', '递归终止条件'],
'数学': ['整数溢出', '负数取模', '0 与 1 的边界'],
'排序与选择': ['比较器是否满足全序', '相同键的稳定性', '第 k 小从 0 还是 1 开始'],
'矩阵与网格': ['边界越界', '起点/终点是否为障碍', '重复访问'],
'链表与指针': ['空链表', '删除头节点', '成环导致死循环'],
'数据库': ['NULL 与空串', '分组键的重复', '并列名次的处理'],
'Shell': ['空行与连续空白', '字段分隔符', '排序稳定性'],
'设计': ['操作序列的并发', '容量上限', '删除后迭代器失效'],
'数组与序列': ['空数组', '单元素', '下标越界与负数下标'],
'综合算法': ['输入为空', '答案不存在', '极端数据规模'],
}

STEP = {
'动态规划': ['定义状态与答案的对应关系', '写出转移方程和初值', '按依赖顺序递推', '从目标状态取答案'],
'二分查找': ['确定单调谓词', '设定闭/半开区间', '循环折半并保持不变量', '返回边界答案'],
'哈希表': ['选择键与值', '边扫描边插入/查询', '命中时更新答案', '处理重复键'],
'滑动窗口': ['初始化左右指针与窗口状态', '右端扩张', '不合法时左端收缩', '每个合法窗口更新答案'],
'图论': ['建图并确定边权', '选择 BFS/DFS/最短路', '维护距离或访问标记', '汇总连通块或目标点'],
'树与递归': ['定义递归函数返回值', '处理空节点', '递归子树并合并', '返回当前子树答案'],
'字符串': ['确定前缀/模式结构', '预处理哈希或前缀函数', '线性扫描匹配', '汇总匹配位置'],
'堆与有序集合': ['选择极值方向', '维护容量或堆序', '弹出无效候选', '取堆顶作为答案'],
'回溯与搜索': ['确定每层决策', '尝试候选并递归', '失败撤销', '达到目标更新答案/剪枝'],
'数学': ['化为公式或同余式', '预处理必要数表', '按公式计算', '处理溢出与边界'],
'排序与选择': ['确定排序键', '排序或维护前 k', '线性扫描统计', '输出结果'],
'矩阵与网格': ['定义方向数组', '遍历每个格子', '向合法邻居转移', '汇总目标格'],
'链表与指针': ['建立虚拟头或快慢指针', '按指针推进', '局部改链', '返回新头'],
'数据库': ['筛选行', '连接/分组', '窗口排名或聚合', '排序输出'],
'Shell': ['逐行读入', '切分字段', '关联数组累计', '排序输出'],
'设计': ['确定容器与不变量', '实现单次操作', '维护容量/顺序', '返回查询结果'],
'数组与序列': ['确定扫描方向', '维护前缀/差分/窗口', '逐元素更新', '输出区间结果'],
'综合算法': ['形式化输入输出', '选择状态表示', '迭代或递归求解', '验证边界'],
}


def thinking(cat, title, tags, diff):
    t = THINK.get(cat, THINK['综合算法'])
    tags_text = '、'.join(tag_zh(x) for x in tags[:4]) or '基础算法'
    return f'''先抓住题目的对象与目标：**{title}**。它被标记为「{tags_text}」，难度为「{DIFF_CN.get(diff, diff)}」。

第一层思考：{t}

第二层思考：不要急着写完整代码，先把“可复用的中间结果”找出来。若暴力枚举会重复计算同一子结构，就用记忆化、前缀和或哈希把结果存下来；若答案具有单调性，就用二分或双指针缩小搜索空间。

第三层思考：确定一个**不变量**——循环每推进一步，它都必须成立。这个不变量既是正确性的骨架，也是边界条件的检查表。最后用题目样例手工走一遍，确认初始状态、转移和终止状态都没有漏项。'''


def math_model(cat, title):
    return MATH.get(cat, MATH['综合算法'])


def steps(cat):
    arr = STEP.get(cat, STEP['综合算法'])
    return '\n'.join(f'{i}. {x}' for i, x in enumerate(arr, 1))


def proof(cat):
    return PROOF.get(cat, PROOF['综合算法'])


def pitfalls(cat):
    return PITFALL.get(cat, PITFALL['综合算法'])


def mermaid(cat, title):
    title = title.replace('"', "'")
    return f'''```mermaid
flowchart LR
    A["读题：{title}"] --> B["抽象：{cat}"]
    B --> C["维护不变量"]
    C --> D["编码与边界"]
    D --> E["样例验证"]
    E --> F["复杂度复核"]
```'''


def build_markdown(p, deep=False):
    tags = p.get('tags') or []
    cat = category_of(tags)
    title = p['title_cn']
    diff = DIFF_CN.get(p['difficulty'], p['difficulty'])
    tagline = ' · '.join(tag_zh(t) for t in tags[:8]) or '算法'
    code = p.get('code') or '# 该题 AC 代码暂未落盘\n'
    lang = p.get('lang', 'python3')
    lang_name = LANG_NAME.get(lang, lang)
    facts = code_analysis(code, lang)
    ctime, cspace = complexity_of(cat, tags, code)
    fm = f'''---
title: "{p['id']}. {title}"
problem_id: "{p['id']}"
slug: "{p['slug']}"
difficulty: "{diff}"
category: "{cat}"
tags: [{', '.join(json.dumps(tag_zh(t), ensure_ascii=False) for t in tags)}]
language: "{lang_name}"
source: "https://leetcode.cn/problems/{p['slug']}/"
generated: "{datetime.now().strftime('%Y-%m-%d')}"
---
'''
    body = f'''
# {p['id']}. {title}

> **难度**：{diff}　**主题**：{tagline}　**代码**：{lang_name}　[原题链接](https://leetcode.cn/problems/{p['slug']}/)

## 一、题意与约束

{html_to_md(p.get('translated_content') or p.get('content'))}

## 二、思考过程

{thinking(cat, title, tags, p['difficulty'])}

## 三、数学模型与数学原理

本题归入 **{cat}**。形式化建模如下：

{math_model(cat, title)}

![{cat}结构示意图](../assets/diagrams/{DIAGRAM.get(cat, 'general')}.svg)

*图：{DIAGRAM_CAPTION.get(cat, '算法结构示意。')}*

## 四、算法设计

{steps(cat)}

## 五、代码实现

```{lang}
{code}
```

## 六、代码解析

| 维度 | 说明 |
| --- | --- |
'''
    for k, v in facts:
        body += f'| {k} | {v} |\n'
    body += f'''
代码的骨架是“维护 {cat} 所需的状态，再按约束逐步推进”。阅读时先盯住状态容器，再盯住每次更新：**任何一次更新都必须让不变量继续成立**。

## 七、正确性论证

{proof(cat)}

## 八、复杂度分析

- **时间**：{ctime}
- **空间**：{cspace}

> 复杂度按算法标签与代码结构推导；常数因子和语言实现会影响实测时间。

## 九、边界与易错点

'''
    for x in pitfalls(cat):
        body += f'- {x}\n'
    body += f'''
## 十、算法地图

{mermaid(cat, title)}

## 十一、小结

- 先识别 **{cat}** 的结构，再选择状态表示。
- 把不变量写进循环，把边界写进初始化。
- 代码通过后再复核复杂度，避免“能过样例但过不了极限数据”。

'''
    if deep:
        body += f'''
## 十二、深读：从会写到写对

这道题适合作为 **{cat}** 的迁移训练。{DEEP.get(cat, DEEP['综合算法'])}

把当前解法拆成三层：

1. **表示层**：输入被压缩成什么状态？状态必须足够小，且能区分不同答案。
2. **转移层**：每一步只改变常数个状态；若一次改变太多，说明状态定义还不够抽象。
3. **证明层**：用「初始成立 → 转移保持 → 终止给出答案」三段式检查，而不是只靠样例。

进一步追问：如果数据规模扩大十倍，当前最昂贵的操作是什么？能否用预处理、单调性、空间换时间或在线维护把它压掉？把答案写进代码注释，下一篇同类题就能直接复用这套骨架。
'''
    return fm + body


def page_html(p, markdown_text, deep=False, prev_p=None, next_p=None):
    md2html = markdown.Markdown(extensions=['extra', 'toc', 'sane_lists'])
    content = md2html.convert(markdown_text)
    # The article shell already prints the title; drop the duplicate H1.
    content = re.sub(r'<h1[^>]*>.*?</h1>\s*', '', content, count=1, flags=re.S)
    title = f"{p['id']}. {p['title_cn']}"
    tags = p.get('tags') or []
    cat = category_of(tags)
    diff = DIFF_CN.get(p['difficulty'], p['difficulty'])
    tag_html = ''.join(f'<a class="chip" href="../index.html?tag={html.escape(tag_zh(t), quote=True)}">{html.escape(tag_zh(t))}</a>' for t in tags[:8])
    cat_key = CATEGORY_KEY.get(cat, 'cat17')
    fn = f"{p['id'].replace(' ', '')}-{p['slug']}"
    def nav(q, label):
        if not q:
            return '<span class="article-nav-empty"></span>'
        qfn = f"{q['id'].replace(' ', '')}-{q['slug']}"
        return (f'<a class="article-nav-link" href="{qfn}.html"><small>{label}</small>'
                f'<strong>{html.escape(str(q["id"]) + ". " + q["title_cn"])}</strong></a>')
    prevnext = '<nav class="article-nav">' + nav(prev_p, '← 上一题') + nav(next_p, '下一题 →') + '</nav>'
    canonical = f'https://lizhengyang-byte.github.io/leetcode-blog/problems/{fn}.html'
    return HTML_PAGE.format(
        title=html.escape(title), desc=html.escape(f"{title} 的题意、数学模型、代码解析与复杂度分析。"),
        body=content, pid=html.escape(p['id']), ptitle=html.escape(p['title_cn']), slug=html.escape(p['slug']),
        diff=html.escape(diff), cat=html.escape(cat), tags=tag_html, lang=html.escape(LANG_NAME.get(p.get('lang','python3'), p.get('lang',''))),
        catkey=cat_key, deep='<span class="deep-badge">深读</span>' if deep else '',
        prevnext=prevnext, canonical=canonical,
        generated=datetime.now().strftime('%Y-%m-%d'),
    )


HTML_PAGE = '''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · LeetCode 全解档案</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canonical}">
<meta name="theme-color" content="#fbf9f4">
<link rel="stylesheet" href="../assets/style.css">
<script>
window.MathJax = {{tex: {{inlineMath: [['$','$'], ['\\\\(','\\\\)']], displayMath: [['$$','$$'], ['\\\\[','\\\\]']]}}}};
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
</head>
<body class="article-page {catkey}">
<header class="topbar"><a class="brand" href="../index.html">LeetCode 全解档案</a><nav><a href="../index.html">题目索引</a><a href="../about.html">关于</a></nav></header>
<main class="article-wrap">
<aside class="article-meta">
<a class="back" href="../index.html">← 返回索引</a>
<div class="badge-row"><span class="diff {diff}">{diff}</span><span class="chip cat">{cat}</span>{deep}</div>
<h1>{pid}. {ptitle}</h1>
<div class="tagrow">{tags}</div>
<div class="meta-line">语言：{lang}</div>
<a class="source" target="_blank" rel="noopener" href="https://leetcode.cn/problems/{slug}/">LeetCode 原题 ↗</a>
</aside>
<article class="prose">{body}</article>
{prevnext}
</main>
<footer class="footer"><p>LeetCode 全解档案 · 3724 道免费题 · 生成于 {generated}</p><p>题目版权归 LeetCode 所有，题解内容仅供学习。</p></footer>
<script src="../assets/app.js"></script>
</body></html>'''

HTML_INDEX = '''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>LeetCode 全解档案 · 3724 道免费题</title>
<meta name="description" content="覆盖 LeetCode 3724 道免费题的题解档案：题意、数学模型、代码解析、复杂度与算法地图。">
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="home">
<header class="topbar"><a class="brand" href="index.html">LeetCode 全解档案</a><nav><a href="index.html">题目索引</a><a href="about.html">关于</a><a href="https://github.com/lizhengyang-byte/leetcode-blog" target="_blank" rel="noopener">GitHub ↗</a></nav></header>
<main>
<section class="hero">
  <div class="hero-kicker">3724 PROBLEMS · ONE ARCHIVE</div>
  <h1>把每一道 LeetCode<br><em>写成可复用的算法模型</em></h1>
  <p>完整题面、AC 代码、数学模型、代码解析、复杂度与算法地图。不是题解堆叠，而是从“会做”到“会讲清楚”。</p>
  <div class="hero-stats">
    <div><strong>3724</strong><span>免费题全覆盖</span></div>
    <div><strong>5</strong><span>代码语言</span></div>
    <div><strong>11</strong><span>文章结构章节</span></div>
  </div>
  <div class="searchbox"><input id="search" type="search" placeholder="搜索题号、标题、标签或关键词…" autocomplete="off"><kbd>/</kbd></div>
</section>
<section class="filters">
  <div class="filter-row"><span>难度</span><button class="pill active" data-diff="all">全部</button><button class="pill" data-diff="简单">简单</button><button class="pill" data-diff="中等">中等</button><button class="pill" data-diff="困难">困难</button></div>
  <div class="filter-row" id="tag-filters"><span>主题</span></div>
</section>
<section class="catalog">
  <div class="catalog-head"><h2 id="catalog-title">全部题目</h2><span id="count"></span></div>
  <div id="cards" class="card-grid"></div>
  <div class="pager"><button id="prev">← 上一页</button><span id="pageinfo"></span><button id="next">下一页 →</button></div>
</section>
</main>
<footer class="footer"><p>LeetCode 全解档案 · 3724 道免费题 · 2026</p><p>题目版权归 LeetCode 所有，题解内容仅供学习。</p></footer>
<script src="assets/app.js"></script>
</body></html>'''

ABOUT = '''# 关于这个档案

这是一个面向算法学习的 LeetCode 中文题解档案。

- 覆盖：LeetCode 中国站全部 **3724 道免费题**。
- 每篇：题意、思考过程、数学模型、算法步骤、AC 代码、代码解析、正确性论证、复杂度、易错点、算法地图。
- 代码：Python 3 3632 篇，MySQL 50 篇，JavaScript 37 篇，Bash 4 篇，C++ 1 篇。
- 分层：全部题目生成标准化档案，并按主题挑选深读篇目。

题目描述与示例版权归 LeetCode 所有；题解与站点内容仅供学习交流。
'''

HTML_ABOUT = '''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>关于 · LeetCode 全解档案</title>
<meta name="description" content="关于 LeetCode 全解档案：3724 道免费题的中文题解、数学模型与代码分析。">
<link rel="canonical" href="https://lizhengyang-byte.github.io/leetcode-blog/about.html">
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="article-page">
<header class="topbar"><a class="brand" href="index.html">LeetCode 全解档案</a><nav><a href="index.html">题目索引</a><a href="about.html">关于</a><a href="https://github.com/lizhengyang-byte/leetcode-blog" target="_blank" rel="noopener">GitHub ↗</a></nav></header>
<main class="article-wrap">
<aside class="article-meta"><a class="back" href="index.html">← 返回索引</a><h1>关于</h1></aside>
<article class="prose">{body}</article>
</main>
<footer class="footer"><p>LeetCode 全解档案 · 3724 道免费题</p><p>题目版权归 LeetCode 所有，题解内容仅供学习。</p></footer>
<script src="assets/app.js"></script>
</body></html>'''

HTML_404 = '''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 · LeetCode 全解档案</title>
<meta name="robots" content="noindex">
<link rel="stylesheet" href="/leetcode-blog/assets/style.css">
</head>
<body class="article-page">
<header class="topbar"><a class="brand" href="/leetcode-blog/index.html">LeetCode 全解档案</a><nav><a href="/leetcode-blog/index.html">题目索引</a><a href="/leetcode-blog/about.html">关于</a></nav></header>
<main class="article-wrap">
<aside class="article-meta"><h1>404</h1></aside>
<article class="prose">
<h2>这一页不在档案里</h2>
<p>题目可能已改名、链接有误，或这个地址尚未生成。</p>
<p><a class="source" href="/leetcode-blog/index.html">返回题目索引 ↗</a></p>
</article>
</main>
<footer class="footer"><p>LeetCode 全解档案 · 3724 道免费题</p></footer>
</body></html>'''


def build(data_path, out_dir, posts_dir=None):
    corpus = json.load(open(data_path, encoding='utf-8'))
    probs = sorted(corpus.values(), key=lambda p: (0, int(re.match(r'\d+', p['id']).group())) if re.match(r'\d+', p['id']) else (1, p['id']))
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(os.path.join(out_dir, 'problems'), exist_ok=True)
    os.makedirs(os.path.join(out_dir, 'md'), exist_ok=True)
    os.makedirs(os.path.join(out_dir, 'assets', 'categories'), exist_ok=True)
    os.makedirs(os.path.join(out_dir, 'data'), exist_ok=True)
    if posts_dir:
        os.makedirs(posts_dir, exist_ok=True)

    # choose deep posts: per category, hardest + lowest acRate
    by_cat = defaultdict(list)
    for p in probs:
        by_cat[category_of(p.get('tags') or [])].append(p)
    deep_slugs = set()
    for cat, arr in by_cat.items():
        arr2 = sorted(arr, key=lambda x: ({'HARD': 0, 'MEDIUM': 1, 'EASY': 2}.get(x['difficulty'], 3), x.get('acRate') or 1))
        deep_slugs |= {x['slug'] for x in arr2[:DEEP_LIMIT_PER_CAT]}

    index = []
    tag_counts = Counter()
    for i, p in enumerate(probs):
        tags = p.get('tags') or []
        cat = category_of(tags)
        for t in tags:
            tag_counts[tag_zh(t)] += 1
        deep = p['slug'] in deep_slugs
        md = build_markdown(p, deep)
        # strip frontmatter for HTML render
        body_md = md.split('---', 2)[2] if md.startswith('---') else md
        fn = f"{p['id'].replace(' ', '')}-{p['slug']}"
        open(os.path.join(out_dir, 'md', fn + '.md'), 'w', encoding='utf-8').write(md)
        if posts_dir:
            open(os.path.join(posts_dir, fn + '.md'), 'w', encoding='utf-8').write(md)
        open(os.path.join(out_dir, 'problems', fn + '.html'), 'w', encoding='utf-8').write(
            page_html(p, body_md, deep, probs[i - 1] if i > 0 else None, probs[i + 1] if i + 1 < len(probs) else None)
        )
        plain = re.sub(r'<[^>]+>', ' ', p.get('translated_content') or p.get('content') or '')
        plain = re.sub(r'\s+', ' ', html.unescape(plain)).strip()
        index.append({'id': p['id'], 'title': p['title_cn'], 'slug': p['slug'], 'url': f"problems/{fn}.html",
                      'difficulty': DIFF_CN.get(p['difficulty'], p['difficulty']), 'category': cat,
                      'tags': [tag_zh(x) for x in tags], 'summary': plain[:110], 'deep': deep})
        if (i + 1) % 400 == 0:
            print('generated', i + 1, '/', len(probs), flush=True)
    json.dump(index, open(os.path.join(out_dir, 'data', 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    open(os.path.join(out_dir, 'index.html'), 'w', encoding='utf-8').write(HTML_INDEX)
    about_body = markdown.markdown(ABOUT, extensions=['extra'])
    open(os.path.join(out_dir, 'about.html'), 'w', encoding='utf-8').write(HTML_ABOUT.format(body=about_body))
    open(os.path.join(out_dir, '404.html'), 'w', encoding='utf-8').write(HTML_404)
    # sitemap and robots
    base = 'https://lizhengyang-byte.github.io/leetcode-blog/'
    sm = ['<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for x in index:
        sm.append(f'<url><loc>{base}{x["url"]}</loc></url>')
    sm.append('</urlset>')
    open(os.path.join(out_dir, 'sitemap.xml'), 'w', encoding='utf-8').write(''.join(sm))
    open(os.path.join(out_dir, 'robots.txt'), 'w', encoding='utf-8').write(
        f'User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n'
    )
    # tag pages? simple index filtering is enough; generate tag manifest
    json.dump(tag_counts, open(os.path.join(out_dir, 'data', 'tags.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    # copy assets from script directory if given
    src_assets = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
    if os.path.isdir(src_assets):
        dst_assets = os.path.join(out_dir, 'assets')
        if os.path.isdir(dst_assets):
            shutil.rmtree(dst_assets)
        shutil.copytree(src_assets, dst_assets)
        open(os.path.join(out_dir, '.nojekyll'), 'w').close()
    print('done', len(probs), 'pages; deep', len(deep_slugs))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default='data/corpus.json')
    ap.add_argument('--out', default='docs')
    ap.add_argument('--posts', default=None)
    a = ap.parse_args()
    build(a.data, a.out, a.posts)
