import os, html

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'diagrams')
os.makedirs(OUT, exist_ok=True)

PALETTE = [
    ('#0f766e', '#d9f0eb'), ('#9a3412', '#fdebd8'), ('#1d4ed8', '#dbe7fb'),
    ('#6d28d9', '#e9e1fb'), ('#9f1239', '#f8dce3'), ('#3f6212', '#e6efd5')
]

def esc(s):
    return html.escape(str(s), quote=False)

def svg(title, subtitle, body, note):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 320" width="920" height="320" role="img" aria-label="{esc(title)}">
<defs>
  <marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#4b4237"/></marker>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#e9dfcc" stroke-width="0.7"/></pattern>
</defs>
<rect width="920" height="320" fill="#f7f1e3"/>
<rect width="920" height="320" fill="url(#grid)" opacity="0.55"/>
<rect x="18" y="18" width="884" height="284" fill="none" stroke="#d8cbb4" stroke-width="1.2"/>
<text x="42" y="55" font-family="Georgia,serif" font-size="22" fill="#2c251d" font-weight="bold">{esc(title)}</text>
<text x="42" y="80" font-family="system-ui,sans-serif" font-size="12" fill="#8a8172">{esc(subtitle)}</text>
<text x="878" y="55" text-anchor="end" font-family="system-ui,sans-serif" font-size="10" fill="#8a8172" letter-spacing="1.5">LEETCODE ARCHIVE</text>
{body}
<text x="42" y="284" font-family="system-ui,sans-serif" font-size="11" fill="#6f6558">{esc(note)}</text>
</svg>'''

def box(x, y, w, h, label, sub='', ci=0, dashed=False):
    stroke, fill = PALETTE[ci % len(PALETTE)]
    dash = ' stroke-dasharray="5 4"' if dashed else ''
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="1.4"{dash}/>'
    out += f'<text x="{x+w/2}" y="{y+h/2 + (2 if sub else 7)}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="15" fill="{stroke}" font-weight="600">{esc(label)}</text>'
    if sub:
        out += f'<text x="{x+w/2}" y="{y+h/2+22}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#6f6558">{esc(sub)}</text>'
    return out

def arrow(x1, y1, x2, y2, label='', curve=0):
    d = f'M{x1},{y1} C{(x1+x2)/2},{y1+curve} {(x1+x2)/2},{y2-curve} {x2},{y2}'
    out = f'<path d="{d}" fill="none" stroke="#4b4237" stroke-width="1.6" marker-end="url(#arrow)"/>'
    if label:
        out += f'<text x="{(x1+x2)/2}" y="{(y1+y2)/2-8}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#6f6558">{esc(label)}</text>'
    return out

def line(x1, y1, x2, y2, label='', width=1.6, dash=False):
    out = f'<path d="M{x1},{y1} L{x2},{y2}" fill="none" stroke="#4b4237" stroke-width="{width}" marker-end="url(#arrow)"' + (' stroke-dasharray="5 4"' if dash else '') + '/>'
    if label:
        out += f'<text x="{(x1+x2)/2}" y="{(y1+y2)/2-7}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#6f6558">{esc(label)}</text>'
    return out

def circle(x, y, label, ci=0, r=24):
    stroke, fill = PALETTE[ci % len(PALETTE)]
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/><text x="{x}" y="{y+5}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" fill="{stroke}" font-weight="600">{esc(label)}</text>'

def text(x, y, s, size=13, color='#2c251d', anchor='start', weight='normal'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="system-ui,sans-serif" font-size="{size}" fill="{color}" font-weight="{weight}">{esc(s)}</text>'

# ---------- category diagrams ----------
specs = {}

def d_dp():
    b = text(80, 120, '状态空间是一张有向无环图', 12, '#6f6558')
    b += box(80, 140, 130, 54, 'dp[i-1][j]', '上方状态', 2)
    b += box(80, 218, 130, 54, 'dp[i][j-1]', '左方状态', 4)
    b += box(380, 176, 140, 58, 'dp[i][j]', '当前状态', 0)
    b += arrow(212, 166, 374, 198, '转移')
    b += arrow(212, 244, 374, 214, '转移')
    b += box(620, 176, 170, 58, 'answer', '目标状态/最值', 3)
    b += arrow(522, 205, 614, 205, '取最优')
    return b, '把重复子问题的答案存进表格，沿依赖方向递推。'
specs['动态规划'] = ('动态规划 · 状态转移图', '先定义状态，再确定每个状态由谁转移而来', d_dp())

def d_graph():
    b = text(70, 116, '顶点表示对象，边表示关系', 12, '#6f6558')
    b += circle(180, 170, 'A', 0) + circle(360, 130, 'B', 2) + circle(360, 230, 'C', 4)
    b += circle(560, 170, 'D', 3) + circle(740, 170, 'E', 1)
    b += line(202, 160, 336, 134, 'w=2') + line(202, 182, 336, 222, 'w=5')
    b += line(384, 142, 538, 166, 'w=1') + line(384, 218, 538, 178, 'w=3') + line(584, 170, 714, 170, 'w=4')
    return b, '从起点出发，按边松弛距离或传播访问标记。'
specs['图论'] = ('图论 · 顶点与边', '把“枚举组合”转化为“在图上传播信息”', d_graph())

def d_bin():
    b = text(70, 116, '每次比较排除一半候选', 12, '#6f6558')
    xs = [80 + i * 95 for i in range(8)]
    for i, x in enumerate(xs):
        b += f'<rect x="{x}" y="150" width="82" height="44" fill="#fbf7ee" stroke="#d8cbb4"/>'
        b += text(x + 41, 177, str(i + 1), 13, '#6f6558', 'middle')
    b += f'<rect x="{xs[2]-4}" y="142" width="{95*3+8}" height="60" fill="#dbe7fb" stroke="#1d4ed8" stroke-width="1.4"/>'
    b += text(xs[2] + 80, 136, 'lo', 12, '#1d4ed8', 'middle') + text(xs[5] + 41, 136, 'hi', 12, '#1d4ed8', 'middle')
    b += f'<line x1="{xs[5]+41}" y1="218" x2="{xs[3]+41}" y2="218" stroke="#9a3412" stroke-width="2" marker-end="url(#arrow)"/>'
    b += text(xs[5] + 60, 236, 'mid 排除一半', 11, '#9a3412')
    return b, '循环不变量：答案始终落在 [lo, hi] 内。'
specs['二分查找'] = ('二分查找 · 区间折半', '维护一个始终包含答案的闭区间', d_bin())

def d_hash():
    b = text(70, 116, '键经哈希进入桶，冲突用链地址法', 12, '#6f6558')
    for i, k in enumerate(['key A', 'key B', 'key C']):
        b += box(70, 145 + i * 42, 120, 30, k, '', i)
        b += line(192, 160 + i * 42, 310, 160 + (i % 3) * 42, '', 1.2)
    for j in range(3):
        b += box(320, 138 + j * 42, 64, 34, f'B[{j}]', '', 5)
        b += box(440, 138 + j * 42, 64, 34, f'node {j}', '', 2, dashed=(j != 0))
        if j != 0:
            b += line(386, 155 + j * 42, 434, 155 + j * 42, '', 1.2)
    b += box(560, 176, 150, 58, 'lookup', '期望 O(1)', 0)
    b += line(510, 200, 552, 200)
    return b, '哈希把“查找”变成一次地址计算，代价是额外空间。'
specs['哈希表'] = ('哈希表 · 桶与链地址法', '键 → 桶 → 同桶链表', d_hash())

def d_window():
    b = text(70, 116, '左右端点只向右移动', 12, '#6f6558')
    for i in range(9):
        x = 80 + i * 80
        b += f'<rect x="{x}" y="150" width="66" height="44" fill="#fbf7ee" stroke="#d8cbb4"/>'
        b += text(x + 33, 178, str(i), 13, '#6f6558', 'middle')
    b += f'<rect x="236" y="142" width="228" height="60" fill="#e6efd5" stroke="#3f6212" stroke-width="1.5"/>'
    b += text(238, 136, 'L', 13, '#3f6212', 'middle') + text(462, 136, 'R', 13, '#3f6212', 'middle')
    b += box(520, 160, 100, 30, 'expand', '', 2) + box(640, 160, 100, 30, 'shrink', '', 4)
    b += text(520, 218, '窗口内的状态可增量维护', 11, '#6f6558')
    return b, '窗口每步只加入或移除一个元素。'
specs['滑动窗口'] = ('滑动窗口 · 双指针区间', '窗口左右端点单调右移', d_window())

def d_tree():
    b = circle(460, 120, 'root', 0, 26)
    b += circle(330, 200, 'L', 2, 24) + circle(590, 200, 'R', 4, 24)
    b += circle(270, 255, 'LL', 5, 20) + circle(390, 255, 'LR', 1, 20)
    b += line(442, 138, 348, 184) + line(478, 138, 572, 184)
    b += line(316, 216, 284, 240) + line(344, 216, 376, 240)
    b += text(460, 278, '返回：子树答案的合并', 11, '#6f6558', 'middle')
    return b, '递归函数先处理空节点，再合并左右子树。'
specs['树与递归'] = ('树与递归 · 子树合并', '把整棵树拆成同构的子问题', d_tree())

def d_string():
    b = text(70, 116, '前缀/模式被压缩成可复用的索引', 12, '#6f6558')
    for i, ch in enumerate('ABABAC'):
        x = 90 + i * 60
        b += f'<rect x="{x}" y="160" width="46" height="42" fill="#fbf7ee" stroke="#d8cbb4"/>'
        b += text(x + 23, 187, ch, 14, '#2c251d', 'middle')
    b += f'<rect x="150" y="208" width="166" height="12" fill="#f8dce3" stroke="#9f1239"/>'
    b += text(156, 238, 'prefix = ABA', 11, '#9f1239')
    b += box(420, 160, 130, 42, 'next[i]', '失配后跳转', 2)
    b += line(318, 181, 414, 181, '匹配失败')
    b += box(600, 160, 180, 42, 'O(n) 扫描', '不回溯文本指针', 0)
    return b, '先预处理模式，再让文本指针只前进不后退。'
specs['字符串'] = ('字符串 · 前缀与匹配', '预处理重复比较，扫描时不再回溯', d_string())

def d_heap():
    vals = [(460, 125, '1'), (350, 190, '3'), (570, 190, '2'), (300, 250, '7'), (400, 250, '4'), (530, 250, '9')]
    b = ''
    for x, y, v in vals:
        b += circle(x, y, v, 0 if y == 125 else (2 if y == 190 else 4), 22)
    for (x, y, _), (x2, y2, _) in [((460,125,''),(350,190,'')), ((460,125,''),(570,190,'')), ((350,190,''),(300,250,'')), ((350,190,''),(400,250,'')), ((570,190,''),(530,250,''))]:
        b += line(x, y + 20, x2, y2 - 20)
    b += text(680, 160, '堆顶 = 当前最小/最大', 12, '#6f6558')
    b += text(680, 186, 'push/pop O(log n)', 11, '#6f6558')
    return b, '只维护局部堆序，不要求整个数组有序。'
specs['堆与有序集合'] = ('堆 · 局部有序', '堆顶给出当前最优候选', d_heap())

def d_backtrack():
    b = circle(460, 115, 'root', 3, 24)
    b += circle(340, 190, '选 A', 0, 24) + circle(580, 190, '选 B', 4, 24)
    b += circle(280, 255, 'A1', 2, 20) + circle(400, 255, 'A2', 2, 20)
    b += line(444, 132, 356, 176) + line(476, 132, 564, 176)
    b += line(326, 208, 290, 240) + line(354, 208, 390, 240)
    b += line(580, 214, 580, 245, '', 1.6, True)
    b += text(596, 258, '剪枝 ×', 13, '#9f1239', 'start', 'bold')
    b += text(460, 290, '失败 → 撤销选择 → 尝试下一分支', 11, '#6f6558', 'middle')
    return b, '解空间是一棵决策树，剪枝提前否定整棵子树。'
specs['回溯与搜索'] = ('回溯 · 决策树与剪枝', '每层做一个选择，失败即撤销', d_backtrack())

def d_math():
    b = box(80, 150, 170, 58, 'a mod m', '同余类', 0)
    b += box(330, 150, 170, 58, 'gcd(a,b)', '欧几里得', 2)
    b += box(580, 150, 170, 58, 'a^b mod m', '快速幂', 3)
    b += line(252, 179, 324, 179, '化简') + line(502, 179, 574, 179, '降规模')
    b += text(80, 124, '把模拟化为封闭形式或不变量', 12, '#6f6558')
    b += text(80, 238, '每一步规模至少减半，复杂度落在对数级', 11, '#6f6558')
    return b, '先找公式，再处理溢出、负数和边界。'
specs['数学'] = ('数学 · 公式与不变量', '同余、最大公约数与快速幂', d_math())

def d_sort():
    b = text(70, 116, '排序后，相邻关系变得可用', 12, '#6f6558')
    vals = [3, 1, 4, 1, 5, 9, 2, 6]
    for i, v in enumerate(vals):
        h = 18 + v * 8
        b += f'<rect x="{90 + i * 54}" y="{250 - h}" width="36" height="{h}" fill="{[PALETTE[0],PALETTE[1],PALETTE[2],PALETTE[4]][v%4][1]}" stroke="{[PALETTE[0],PALETTE[1],PALETTE[2],PALETTE[4]][v%4][0]}"/>'
    b += text(90, 278, '原始序列', 11, '#6f6558')
    b += line(560, 170, 620, 170, '排序', 1.6)
    for i, v in enumerate(sorted(vals)):
        h = 18 + v * 8
        b += f'<rect x="{640 + i * 32}" y="{250 - h}" width="22" height="{h}" fill="#e6efd5" stroke="#3f6212"/>'
    b += text(640, 278, '单调序列：扫描/二分/去重', 11, '#6f6558')
    return b, '排序把无序集合变成可利用的单调结构。'
specs['排序与选择'] = ('排序 · 从无序到单调', '一次排序，后续只做线性扫描', d_sort())

def d_matrix():
    b = ''
    for r in range(4):
        for c in range(6):
            b += f'<rect x="{90+c*70}" y="{135+r*42}" width="60" height="34" fill="#fbf7ee" stroke="#d8cbb4"/>'
    path = [(0,0),(1,0),(1,1),(2,1),(2,2),(3,2),(3,3),(3,3)]
    b += f'<path d="M120,152 L190,152 L190,194 L260,194 L260,236 L330,236 L330,278 L330,278" fill="none" stroke="#0f766e" stroke-width="3"/>'
    b += text(560, 160, '方向数组统一邻居枚举', 12, '#6f6558')
    b += text(560, 186, 'dx/dy 处理上下左右', 11, '#6f6558')
    b += text(560, 212, '访问标记避免重复', 11, '#6f6558')
    return b, '网格是隐式图：格子为点，四邻为边。'
specs['矩阵与网格'] = ('矩阵 · 隐式图', '方向数组把邻居枚举标准化', d_matrix())

def d_list():
    b = ''
    for i, v in enumerate([1, 2, 3, 4]):
        b += box(90 + i * 170, 165, 110, 46, f'node {v}', f'next →', i)
        if i < 3:
            b += line(202 + i * 170, 188, 254 + i * 170, 188)
    b += text(90, 138, '指针只能顺序前进', 12, '#6f6558')
    b += text(90, 246, '虚拟头节点：统一删除头节点与中间节点', 11, '#6f6558')
    b += text(90, 270, '局部反转：prev / cur / next 三指针', 11, '#6f6558')
    return b, '链表操作的核心是不丢链、不成环。'
specs['链表与指针'] = ('链表 · 指针改链', '虚拟头节点与三指针反转', d_list())

def d_db():
    b = ''
    cols = ['id', 'name', 'score']
    widths = [80, 220, 140]
    x = 90
    for c, w in zip(cols, widths):
        b += f'<rect x="{x}" y="135" width="{w}" height="36" fill="#dbe7fb" stroke="#1d4ed8"/>'
        b += text(x + w/2, 158, c, 12, '#1d4ed8', 'middle', 'bold')
        x += w
    rows = [('1', 'Alice', '90'), ('2', 'Bob', '85'), ('3', 'Alice', '95')]
    for r, row in enumerate(rows):
        x = 90
        for val, w in zip(row, widths):
            b += f'<rect x="{x}" y="{171+r*36}" width="{w}" height="36" fill="#fbf7ee" stroke="#d8cbb4"/>'
            b += text(x + w/2, 194 + r*36, val, 11, '#2c251d', 'middle')
            x += w
    b += text(620, 160, 'GROUP BY name', 12, '#6f6558')
    b += text(620, 188, '→ Alice: 2 行', 11, '#6f6558')
    b += text(620, 214, '窗口函数：不折叠行', 11, '#6f6558')
    return b, '先筛选、再分组/连接、最后排序输出。'
specs['数据库'] = ('数据库 · 分组与窗口', '同键行进同一组，聚合后归约', d_db())

def d_shell():
    b = f'<rect x="90" y="120" width="740" height="130" rx="6" fill="#241f1a"/>'
    lines = ['$ awk -F, \'{ sum[$1] += $2 }\'', '       END { for (k in sum) print k, sum[k] }\' data.csv', '> 输出按 key 汇总后的结果']
    for i, s in enumerate(lines):
        b += f'<text x="112" y="{152+i*30}" font-family="ui-monospace,monospace" font-size="13" fill="#e9dfcc">{esc(s)}</text>'
    b += text(90, 278, '逐行读入 → 切分字段 → 关联数组累计 → 排序输出', 11, '#6f6558')
    return b, '流式扫描，不在内存中保存整张表。'
specs['Shell'] = ('Shell · 流式文本处理', '逐行扫描与关联数组累计', d_shell())

def d_design():
    b = box(330, 120, 260, 50, 'capacity = k', '容量上限', 0)
    b += box(120, 200, 190, 54, 'get(key)', '命中则刷新', 2)
    b += box(370, 200, 190, 54, 'put(key)', '满则淘汰', 4)
    b += box(620, 200, 190, 54, 'evict', 'LRU/LFU', 3)
    b += line(360, 172, 236, 194) + line(460, 172, 460, 194) + line(560, 172, 700, 194)
    b += text(330, 278, '每个操作前后，公开不变量保持不变', 11, '#6f6558')
    return b, '数据结构题先写不变量，再写每个操作如何恢复它。'
specs['设计'] = ('设计 · 容器不变量', 'get / put / evict 的均摊代价', d_design())

def d_array():
    b = text(70, 118, '前缀和：区间和 = 两个前缀相减', 12, '#6f6558')
    vals = [2, 4, 1, 3, 5, 2]
    pref = [0]
    for v in vals: pref.append(pref[-1] + v)
    for i, v in enumerate(vals):
        b += f'<rect x="{90+i*75}" y="150" width="64" height="42" fill="#fbf7ee" stroke="#d8cbb4"/>'
        b += text(122+i*75, 177, str(v), 12, '#2c251d', 'middle')
    for i, v in enumerate(pref):
        b += f'<rect x="{90+i*75}" y="208" width="64" height="42" fill="#e6efd5" stroke="#3f6212"/>'
        b += text(122+i*75, 235, str(v), 12, '#3f6212', 'middle')
    b += box(610, 160, 200, 50, 'sum(l..r)', '= P[r+1] - P[l]', 2)
    return b, '预处理一次，之后每次区间查询 O(1)。'
specs['数组与序列'] = ('数组 · 前缀和', '把区间查询化为两个前缀之差', d_array())

def d_general():
    b = box(70, 150, 150, 50, '输入', '规模 n', 0)
    b += box(270, 150, 170, 50, '状态表示', '抽象不变量', 2)
    b += box(490, 150, 150, 50, '求解', '转移/搜索', 4)
    b += box(690, 150, 150, 50, '输出', '答案', 1)
    b += line(222, 175, 264, 175) + line(442, 175, 484, 175) + line(642, 175, 684, 175)
    b += text(70, 124, '形式化 → 建模 → 求解 → 验证', 12, '#6f6558')
    b += text(70, 236, '最后用样例和极限数据复核边界', 11, '#6f6558')
    return b, '任何算法题都可以还原成这四步。'
specs['综合算法'] = ('综合算法 · 四步框架', '形式化、建模、求解、验证', d_general())

for key, (title, sub, (body, note)) in specs.items():
    fn = {'动态规划':'dp','图论':'graph','二分查找':'binary','哈希表':'hash','滑动窗口':'window','树与递归':'tree','字符串':'string','堆与有序集合':'heap','回溯与搜索':'backtrack','数学':'math','排序与选择':'sort','矩阵与网格':'matrix','链表与指针':'linked-list','数据库':'database','Shell':'shell','设计':'design','数组与序列':'array','综合算法':'general'}[key]
    open(os.path.join(OUT, fn + '.svg'), 'w', encoding='utf-8').write(svg(title, sub, body, note))
print('wrote', len(specs), 'diagrams')
