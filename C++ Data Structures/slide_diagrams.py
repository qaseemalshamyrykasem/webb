"""SVG and HTML diagram helpers for deep lecture slides."""

def memory_row(values, indices=None, addresses=None, highlight=None, label=""):
    """Generate horizontal memory cell diagram."""
    if indices is None:
        indices = list(range(len(values)))
    cells = []
    for i, v in enumerate(values):
        hl = ""
        if highlight is not None:
            if isinstance(highlight, list) and i in highlight:
                hl = " hl"
            elif not isinstance(highlight, list) and i == highlight:
                hl = " hl"
        addr = f'<span class="memory-address">{addresses[i]}</span>' if addresses else ""
        cells.append(f'''<div class="memory-cell{hl}">
          <span class="index">[{indices[i]}]</span>
          <span class="value">{v}</span>{addr}
        </div>''')
    lbl = f'<p class="diagram-label">{label}</p>' if label else ""
    return f'{lbl}<div class="memory-grid">{"".join(cells)}</div>'


def memory_stack_diagram():
    return '''<div class="stack-diagram">
  <div class="mem-region heap">
    <span class="region-title">Heap — كومة الذاكرة</span>
    <div class="region-desc">تخصيص ديناميكي: new, malloc, vector</div>
    <div class="heap-blocks">
      <div class="block dyn">vector&lt;int&gt;<br><small>ديناميكي</small></div>
      <div class="block dyn">new int[100]<br><small>ديناميكي</small></div>
    </div>
  </div>
  <div class="mem-region stack">
    <span class="region-title">Stack — المكدس</span>
    <div class="region-desc">متغيرات محلية، مصفوفات ثابتة</div>
    <div class="stack-blocks">
      <div class="block local">main()</div>
      <div class="block local">int arr[5]<br><small>20 بايت</small></div>
      <div class="block local">int x = 10</div>
      <div class="block local">return addr</div>
    </div>
    <div class="stack-arrow">&#8593; نمو المكدس</div>
  </div>
</div>'''


def big_o_chart_svg():
    return '''<svg viewBox="0 0 520 300" class="bigo-chart" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="g1" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#8C1515"/><stop offset="100%" stop-color="#003262"/>
    </linearGradient>
  </defs>
  <rect x="50" y="20" width="440" height="240" fill="#fafafa" stroke="#ddd"/>
  <line x1="50" y1="260" x2="490" y2="260" stroke="#333" stroke-width="2"/>
  <line x1="50" y1="260" x2="50" y2="20" stroke="#333" stroke-width="2"/>
  <text x="270" y="290" text-anchor="middle" font-size="11" fill="#666">n (حجم المدخلات)</text>
  <text x="20" y="140" text-anchor="middle" font-size="11" fill="#666" transform="rotate(-90 20 140)">العمليات</text>
  <path d="M 50 258 L 490 240" stroke="#049FD9" stroke-width="2.5" fill="none"/>
  <text x="460" y="235" font-size="10" fill="#049FD9" font-weight="bold">O(1)</text>
  <path d="M 50 258 L 490 180" stroke="#2ecc71" stroke-width="2" fill="none"/>
  <text x="460" y="175" font-size="10" fill="#2ecc71" font-weight="bold">O(log n)</text>
  <path d="M 50 258 L 490 120" stroke="#f39c12" stroke-width="2" fill="none"/>
  <text x="460" y="115" font-size="10" fill="#f39c12" font-weight="bold">O(n)</text>
  <path d="M 50 258 Q 200 200 490 60" stroke="#e67e22" stroke-width="2" fill="none"/>
  <text x="460" y="55" font-size="10" fill="#e67e22" font-weight="bold">O(n log n)</text>
  <path d="M 50 258 Q 150 250 490 30" stroke="#8C1515" stroke-width="2.5" fill="none"/>
  <text x="460" y="25" font-size="10" fill="#8C1515" font-weight="bold">O(n²)</text>
  <path d="M 50 258 C 100 255 120 200 490 22" stroke="#2c3e50" stroke-width="1.5" fill="none" stroke-dasharray="4"/>
  <text x="400" y="18" font-size="9" fill="#2c3e50">O(2ⁿ)</text>
</svg>'''


def ds_classification_tree():
    return '''<div class="tree-diagram">
  <div class="tree-root">هياكل البيانات</div>
  <div class="tree-branches">
    <div class="tree-branch">
      <div class="tree-node linear">خطية (Linear)</div>
      <div class="tree-children">
        <span>Array</span><span>Linked List</span><span>Stack</span><span>Queue</span>
      </div>
    </div>
    <div class="tree-branch">
      <div class="tree-node nonlinear">غير خطية (Non-Linear)</div>
      <div class="tree-children">
        <span>Tree</span><span>Graph</span><span>Heap</span>
      </div>
    </div>
  </div>
  <div class="tree-branches second">
    <div class="tree-branch">
      <div class="tree-node static">ثابتة الحجم</div>
      <div class="tree-children"><span>Array</span></div>
    </div>
    <div class="tree-branch">
      <div class="tree-node dynamic">ديناميكية</div>
      <div class="tree-children"><span>Vector</span><span>Linked List</span></div>
    </div>
  </div>
</div>'''


def adt_vs_ds_diagram():
    return '''<div class="adt-diagram">
  <div class="adt-layer">
    <div class="layer-title">طبقة ADT — ماذا؟</div>
    <div class="adt-box">Stack Interface<br><small>push() · pop() · top() · isEmpty()</small></div>
  </div>
  <div class="impl-arrow">&#8595; تُنفَّذ بـ</div>
  <div class="impl-layer">
    <div class="impl-box">Array-based Stack<br><small>سريع · حجم محدود</small></div>
    <div class="impl-box">Linked List Stack<br><small>مرن · overhead إضافي</small></div>
  </div>
</div>'''


def linear_search_steps(key=30):
    arr = [15, 42, 8, 30, 23]
    steps = []
    for i, v in enumerate(arr):
        found = v == key
        hl = i
        status = "✓ وُجد!" if found else ("✗ ليس هذا" if i < len(arr)-1 or not found else "✗ غير موجود")
        steps.append((arr.copy(), hl, f"الخطوة {i+1}: arr[{i}] = {v} — مقارنة مع {key} → {status}"))
        if found:
            break
    if arr[-1] != key and all(v != key for v in arr):
        pass
    return steps


def binary_search_steps(key=23):
    arr = [8, 15, 23, 30, 42]
    lo, hi = 0, len(arr) - 1
    steps = []
    step_num = 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        cmp = "=" if arr[mid] == key else ("<" if arr[mid] < key else ">")
        status = "✓ وُجد!" if arr[mid] == key else f"arr[mid] {cmp} key"
        hl = list(range(lo, hi + 1))
        steps.append((arr.copy(), mid, lo, hi, f"الخطوة {step_num}: lo={lo}, hi={hi}, mid={mid}, arr[mid]={arr[mid]} → {status}"))
        if arr[mid] == key:
            break
        if arr[mid] < key:
            lo = mid + 1
        else:
            hi = mid - 1
        step_num += 1
    return steps


def insertion_frames():
    """Step-by-step insertion of 25 at index 2."""
    frames = [
        ([10, 20, 30, 40, 50, 0], None, "الحالة الأولية — نريد إدراج 25 في الموضع 2"),
        ([10, 20, 30, 30, 40, 50], 2, "① إزاحة: arr[4]←arr[3], arr[3]←arr[2]"),
        ([10, 20, 25, 30, 40, 50], 2, "② إدراج: arr[2] = 25"),
    ]
    return frames


def deletion_frames():
    return [
        ([10, 20, 30, 40, 50], 2, "الحالة الأولية — نريد حذف الموضع 2 (القيمة 30)"),
        ([10, 20, 40, 40, 50], 2, "① إزاحة لليسار: arr[2]←arr[3], arr[3]←arr[4]"),
        ([10, 20, 40, 50, 50], None, "② تقليل الحجم: n = n - 1"),
    ]


def bubble_sort_frames():
    """First pass of bubble sort."""
    arr = [64, 34, 25, 12, 22]
    return [
        ([64, 34, 25, 12, 22], [0, 1], "المقارنة: arr[0]=64 > arr[1]=34 → تبديل"),
        ([34, 64, 25, 12, 22], [1, 2], "المقارنة: arr[1]=64 > arr[2]=25 → تبديل"),
        ([34, 25, 64, 12, 22], [2, 3], "المقارنة: arr[2]=64 > arr[3]=12 → تبديل"),
        ([34, 25, 12, 64, 22], [3, 4], "المقارنة: arr[3]=64 > arr[4]=22 → تبديل"),
        ([34, 25, 12, 22, 64], None, "نهاية الجولة 1: أكبر عنصر (64) في مكانه النهائي"),
    ]


def matrix_2d_diagram():
    return '''<div class="matrix-visual">
  <div class="matrix-grid">
    <div class="m-row"><div class="m-cell h"> </div><div class="m-cell h">j=0</div><div class="m-cell h">j=1</div><div class="m-cell h">j=2</div><div class="m-cell h">j=3</div></div>
    <div class="m-row"><div class="m-cell h">i=0</div><div class="m-cell">1</div><div class="m-cell">2</div><div class="m-cell">3</div><div class="m-cell">4</div></div>
    <div class="m-row"><div class="m-cell h">i=1</div><div class="m-cell">5</div><div class="m-cell hl">6</div><div class="m-cell">7</div><div class="m-cell">8</div></div>
    <div class="m-row"><div class="m-cell h">i=2</div><div class="m-cell">9</div><div class="m-cell">10</div><div class="m-cell">11</div><div class="m-cell">12</div></div>
  </div>
  <div class="matrix-linear">
    <p class="diagram-label">الترتيب في الذاكرة (Row-Major):</p>
    <div class="memory-grid small">
      <div class="memory-cell"><span class="index">0</span><span class="value">1</span></div>
      <div class="memory-cell"><span class="index">1</span><span class="value">2</span></div>
      <div class="memory-cell"><span class="index">2</span><span class="value">3</span></div>
      <div class="memory-cell"><span class="index">3</span><span class="value">4</span></div>
      <div class="memory-cell"><span class="index">4</span><span class="value">5</span></div>
      <div class="memory-cell hl"><span class="index">5</span><span class="value">6</span></div>
      <div class="memory-cell"><span class="index">6</span><span class="value">7</span></div>
      <div class="memory-cell"><span class="index">7</span><span class="value">8</span></div>
      <div class="memory-cell"><span class="index">8</span><span class="value">9</span></div>
      <div class="memory-cell"><span class="index">9</span><span class="value">10</span></div>
      <div class="memory-cell"><span class="index">10</span><span class="value">11</span></div>
      <div class="memory-cell"><span class="index">11</span><span class="value">12</span></div>
    </div>
    <p class="formula">matrix[1][1] = العنصر في الموضع 5 = i × cols + j = 1×4 + 1</p>
  </div>
</div>'''


def pointer_arithmetic_diagram():
    return '''<div class="ptr-diagram">
  <div class="ptr-formula">
    <code>address(arr[i]) = base + i × sizeof(int)</code>
    <code>address(arr[i]) = 0x1000 + i × 4</code>
  </div>
  <div class="memory-grid">
    <div class="memory-cell"><span class="index">arr[0]</span><span class="value">10</span><span class="memory-address">0x1000</span></div>
    <div class="memory-cell"><span class="index">arr[1]</span><span class="value">20</span><span class="memory-address">0x1004</span></div>
    <div class="memory-cell hl"><span class="index">arr[2]</span><span class="value">30</span><span class="memory-address">0x1008</span></div>
    <div class="memory-cell"><span class="index">arr[3]</span><span class="value">40</span><span class="memory-address">0x100C</span></div>
  </div>
  <p class="diagram-note">*(arr + 2) = arr[2] = 30 — المؤشرات والفهارس مترابطان</p>
</div>'''
