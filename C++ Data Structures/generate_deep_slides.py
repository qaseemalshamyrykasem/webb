#!/usr/bin/env python3
"""Generate deep, diagram-rich C++ Data Structures Lecture 1 HTML slides."""
from pathlib import Path
from slide_styles import STYLES
from slide_diagrams import (
    memory_row, memory_stack_diagram, big_o_chart_svg, ds_classification_tree,
    adt_vs_ds_diagram, linear_search_steps, binary_search_steps,
    insertion_frames, deletion_frames, bubble_sort_frames,
    matrix_2d_diagram, pointer_arithmetic_diagram,
)

OUTPUT = Path(__file__).parent / "lecture-01-intro-arrays.html"
slides = []


def S(content):
    slides.append(content)


def section(title, subtitle=""):
    sub = f"<p>{subtitle}</p>" if subtitle else ""
    S(f'<section class="section-slide"><h2>{title}</h2>{sub}</section>')


def title_slide():
    S("""<section class="title-slide">
      <p class="course-code">CS 201 — DATA STRUCTURES &amp; ALGORITHMS</p>
      <h1>هياكل البيانات<br>في لغة C++</h1>
      <p class="subtitle">المحاضرة الأولى — نسخة موسّعة<br>مقدمة شاملة + المصفوفات والعمليات (شرح معمّق)</p>
      <p class="instructor">المستوى الثاني — علوم الحاسوب</p>
      <div class="badge-row"><span>Stanford CS106B</span><span>MIT 6.006</span><span>Cisco Academy</span></div>
    </section>""")


def code_block(code):
    return f"<pre><code>{code}</code></pre>"


# ─── BUILD SLIDES ───────────────────────────────────────────────

title_slide()

S("""<section><h2>محتوى المحاضرة الموسّع</h2>
<ol style="font-size:.72em">
<li>مقدمة عميقة: البيانات، المعلومات، هياكل البيانات</li>
<li>لماذا هياكل البيانات؟ — أمثلة من العالم الحقيقي</li>
<li>ADT مقابل التنفيذ — مع رسوم توضيحية</li>
<li>تصنيف شامل + خارطة المقرر</li>
<li>تعقيد الخوارزميات Big-O — شرح + رسم بياني</li>
<li>نموذج الذاكرة: Stack vs Heap</li>
<li>المصفوفات: التعريف، الذاكرة، المؤشرات</li>
<li>العمليات خطوة بخطوة: بحث، إدراج، حذف، ترتيب</li>
<li>المصفوفات 2D + Array vs Vector</li>
<li>أخطاء شائعة + تمارين بحلول مفصّلة</li>
</ol>
<div class="info-box"><strong>هذه النسخة:</strong> ~55 شريحة مع رسوم SVG، مخططات ذاكرة، وشرح خطوة بخطوة لكل عملية.</div>
</section>""")

section("الجزء الأول", "مقدمة معمّقة في هياكل البيانات")

S("""<section><h2>رحلة البيانات: من الواقع إلى البرنامج</h2>
<div class="flow-steps">
  <span class="flow-step">الواقع</span><span class="flow-arrow">→</span>
  <span class="flow-step">بيانات خام</span><span class="flow-arrow">→</span>
  <span class="flow-step">تنظيم</span><span class="flow-arrow">→</span>
  <span class="flow-step">هيكل بيانات</span><span class="flow-arrow">→</span>
  <span class="flow-step">خوارزمية</span><span class="flow-arrow">→</span>
  <span class="flow-step">معلومات مفيدة</span>
</div>
<div class="analogy-box"><strong>تشبيه:</strong> البيانات = كتب مبعثرة على الأرض. هيكل البيانات = رف مكتبة منظّم (حسب موضوع، مؤلف، أو تاريخ). الخوارزمية = طريقة البحث عن كتاب معيّن.</div>
<ul>
<li><strong>بدون تنظيم:</strong> للبحث عن رقم طالب بين 10,000 طالب تحتاج فحص الجميع</li>
<li><strong>مع هيكل مناسب:</strong> Hash Table يجد الطالب في O(1) تقريباً</li>
</ul></section>""")

S("""<section><h2>البيانات vs المعلومات</h2>
<div class="two-columns">
<div>
<h3>بيانات خام (Data)</h3>
<ul><li>أرقام بدون سياق: <code>25, 30, 18, 42</code></li>
<li>لا معنى واضح</li><li>لا يمكن اتخاذ قرار بناءً عليها</li></ul>
</div>
<div>
<h3>معلومات (Information)</h3>
<ul><li>بيانات + سياق + تنظيم</li>
<li><code>درجات: أحمد=25, سارة=30, علي=18, نور=42</code></li>
<li>يمكن حساب المتوسط، الأعلى، الترتيب...</li></ul>
</div>
</div>
<div class="highlight-box">هيكل البيانات هو <strong>الجسر</strong> بين البيانات الخام والمعلومات المفيدة — يحدد كيف نخزّن وننظّم ونصل للبيانات.</div>
</section>""")

S(f"""<section><h2>ما هي هياكل البيانات؟ — تعريف دقيق</h2>
<div class="highlight-box">هيكل البيانات = مجموعة من القواعد الرياضية والمنطقية التي تحدد:<br>
① <strong>تمثيل</strong> البيانات في الذاكرة &nbsp; ② <strong>العلاقات</strong> بين العناصر &nbsp; ③ <strong>العمليات</strong> المسموحة وكفاءتها</div>
<ul>
<li>كل هيكل = <strong>حل توازن</strong> بين: السرعة، الذاكرة، البساطة، المرونة</li>
<li>لا يوجد هيكل "أفضل" مطلقاً — يعتمد على <strong>المشكلة</strong></li>
<li>نفس البيانات يمكن تخزينها بعدة هياكل — الأداء يختلف جذرياً</li>
</ul>
<div class="analogy-box"><strong>مثال يومي:</strong> تخزين أسماء 1000 موظف في ورقة واحدة (Array) vs دفتر فهرس (HashMap) — البحث بالاسم في الأولى O(n)، في الثانية O(1).</div>
</section>""")

S("""<section><h2>لماذا ندرس هياكل البيانات؟</h2>
<table><thead><tr><th>المجال</th><th>الهيكل المستخدم</th><th>السبب</th></tr></thead>
<tbody>
<tr><td>Google Search</td><td>Inverted Index + Graph</td><td>بحث فوري في مليارات الصفحات</td></tr>
<tr><td>Facebook</td><td>Graph (Social Network)</td><td>اقتراح أصدقاء، News Feed</td></tr>
<tr><td>GPS / خرائط</td><td>Graph + Priority Queue</td><td>أقصر مسار (Dijkstra)</td></tr>
<tr><td>قواعد البيانات</td><td>B-Tree, B+Tree</td><td>فهرسة سريعة على القرص</td></tr>
<tr><td>مكالمات Zoom</td><td>Queue, Buffer</td><td>بث الفيديو بدون تقطيع</td></tr>
<tr><td>Undo في المحرر</td><td>Stack</td><td>تراجع LIFO</td></tr>
</tbody></table>
<div class="info-box">في مقابلات Google, Meta, Amazon — أسئلة هياكل البيانات = 40-60% من المقابلة التقنية.</div>
</section>""")

S(f"""<section><h2>ADT مقابل Data Structure</h2>
{adt_vs_ds_diagram()}
<table style="margin-top:.8em"><thead><tr><th></th><th>ADT</th><th>Data Structure</th></tr></thead>
<tbody>
<tr><td>السؤال</td><td>ماذا يفعل؟</td><td>كيف يُنفَّذ؟</td></tr>
<tr><td>التركيز</td><td>الواجهة والعقد</td><td>الذاكرة والأداء</td></tr>
<tr><td>مثال</td><td>Queue: enqueue, dequeue</td><td>Array Queue vs Linked Queue</td></tr>
</tbody></table>
</section>""")

S(f"""<section><h2>تصنيف هياكل البيانات</h2>
{ds_classification_tree()}
<table style="margin-top:.6em"><thead><tr><th>المعيار</th><th>أنواع</th><th>ملاحظة</th></tr></thead>
<tbody>
<tr><td>الترتيب</td><td>خطية / غير خطية</td><td>هل لكل عنصر سلف واحد فقط؟</td></tr>
<tr><td>الحجم</td><td>ثابت / ديناميكي</td><td>Array ثابت vs Vector ديناميكي</td></tr>
<tr><td>الوصول</td><td>عشوائي / تسلسلي</td><td>O(1) vs O(n)</td></tr>
<tr><td>الموقع</td><td>Stack / Heap</td><td>سرعة التخصيص والتحرير</td></tr>
</tbody></table>
</section>""")

S("""<section><h2>خارطة المقرر الكاملة</h2>
<table><thead><tr><th>#</th><th>المحاضرة</th><th>الهياكل</th><th>الخوارزميات</th></tr></thead>
<tbody>
<tr><td>1</td><td>المصفوفات</td><td>Array, 2D Array</td><td>Linear/Binary Search, Sort</td></tr>
<tr><td>2</td><td>المكدسات</td><td>Stack</td><td>Parenthesis Matching, DFS</td></tr>
<tr><td>3</td><td>الطوابير</td><td>Queue, Deque, Circular</td><td>BFS, Scheduling</td></tr>
<tr><td>4</td><td>القوائم المترابطة</td><td>Singly, Doubly, Circular LL</td><td>Reverse, Merge, Cycle Detect</td></tr>
<tr><td>5</td><td>الأشجار</td><td>BST, Traversals</td><td>In/Pre/Post Order</td></tr>
<tr><td>6</td><td>أشجار متقدمة</td><td>AVL, Heap, Trie</td><td>Balancing, Heapify</td></tr>
<tr><td>7</td><td>الرسوم البيانية</td><td>Directed/Undirected, Adjacency</td><td>BFS, DFS, Dijkstra</td></tr>
<tr><td>8</td><td>الخوارزميات</td><td>—</td><td>Merge/Quick Sort, DP, Greedy</td></tr>
</tbody></table></section>""")

section("الجزء الثاني", "تعقيد الخوارزميات — Big-O")

S(f"""<section><h2>ما هو Big-O؟ — الفكرة الأساسية</h2>
<div class="highlight-box">Big-O يصف <strong>أسوأ حالة</strong> لنمو وقت التنفيذ أو الذاكرة مع زيادة حجم المدخلات <em>n</em>.<br>نهمل الثوابت والحدود الدنيا — نركّز على <strong>الاتجاه العام</strong> للنمو.</div>
{big_o_chart_svg()}
<p class="slide-caption">كلما انحنى المنحنى لأعلى = أبطأ مع البيانات الكبيرة</p>
</section>""")

S("""<section><h2>تحليل Big-O — أمثلة عملية</h2>
<table><thead><tr><th>الترميز</th><th>n=10</th><th>n=1,000</th><th>n=1,000,000</th><th>مثال</th></tr></thead>
<tbody>
<tr><td class="complexity">O(1)</td><td>1</td><td>1</td><td>1</td><td>arr[i]</td></tr>
<tr><td class="complexity">O(log n)</td><td>~3</td><td>~10</td><td>~20</td><td>Binary Search</td></tr>
<tr><td class="complexity">O(n)</td><td>10</td><td>1,000</td><td>1,000,000</td><td>Linear Search</td></tr>
<tr><td class="complexity">O(n log n)</td><td>~33</td><td>~10,000</td><td>~20,000,000</td><td>Merge Sort</td></tr>
<tr><td class="complexity">O(n²)</td><td>100</td><td>1,000,000</td><td>10¹²</td><td>Bubble Sort</td></tr>
</tbody></table>
<div class="warn-box"><strong>قاعدة ذهبية:</strong> O(n²) مع n=1,000,000 = تريليون عملية — قد يستغرق ساعات! O(n log n) = 20 مليون — ثوانٍ.</div>
</section>""")

S("""<section><h2>قواعد حساب Big-O</h2>
<ol style="font-size:.72em">
<li><strong>الحلقات المتداخلة:</strong> اضرب → O(n²)</li>
<li><strong>الحلقات المتسلسلة:</strong> اجمع → O(n+m)</li>
<li><strong>تجاهل الثوابت:</strong> O(2n) = O(n), O(500) = O(1)</li>
<li><strong>الحدود الدنيا:</strong> O(n² + n) = O(n²)</li>
<li><strong>التقسيم:</strong> T(n)=2T(n/2)+O(n) → O(n log n)</li>
</ol>""" + code_block("""<span class="com">// O(n) — حلقة واحدة</span>
<span class="kw">for</span> (<span class="type">int</span> i = <span class="num">0</span>; i &lt; n; i++) { ... }

<span class="com">// O(n²) — حلقتان متداخلتان</span>
<span class="kw">for</span> (<span class="type">int</span> i = <span class="num">0</span>; i &lt; n; i++)
  <span class="kw">for</span> (<span class="type">int</span> j = <span class="num">0</span>; j &lt; n; j++) { ... }

<span class="com">// O(log n) — تقسيم المساحة</span>
<span class="kw">while</span> (n &gt; <span class="num">1</span>) { n = n / <span class="num">2</span>; }""") + "</section>")

section("الجزء الثالث", "نموذج الذاكرة والمصفوفات")

S(f"""<section><h2>نموذج الذاكرة في C++</h2>
{memory_stack_diagram()}
<ul style="font-size:.7em;margin-top:.5em">
<li><strong>Stack:</strong> سريع، تلقائي، محدود الحجم — للمتغيرات المحلية و<code>int arr[n]</code></li>
<li><strong>Heap:</strong> مرن، يدوي (<code>new</code>/<code>delete</code>) — لـ <code>vector</code> و<code>new int[n]</code></li>
<li>المصفوفة الثابتة = Stack (عادةً) | Vector = Heap (داخلياً)</li>
</ul></section>""")

S("""<section><h2>ما هي المصفوفة؟ — تعريف معمّق</h2>
<div class="highlight-box">المصفوفة = مجموعة من <em>n</em> عنصر من نفس النوع، مخزّنة في <strong>مواقع متجاورة</strong> في الذاكرة،
يُصل إليها بـ <strong>فهرس</strong> صحيح يبدأ من 0.</div>
<div class="two-columns">
<ul><li>حجم ثابت عند التعريف</li><li>وصول عشوائي O(1)</li><li>ذاكرة متجاورة = cache-friendly</li><li>أبسط هيكل خطي</li></ul>
<ul><li>إدراج/حذف مكلف O(n)</li><li>حجم لا يتغير</li><li>خطر تجاوز الحدود</li><li>تمرير كمؤشر للدوال</li></ul>
</div>
<div class="analogy-box"><strong>تشبيه:</strong> صف من 5 خزائن متجاورة في ممر — تعرف عنوان الخزينة الأولى + رقم الخزينة = تصل فوراً O(1). لإضافة خزينة في الوسط تحتاج تحريك الباقي.</div>
</section>""")

S(code_block("""<span class="com">// ═══ طرق تعريف المصفوفة في C++ ═══</span>

<span class="com">// 1. حجم فقط — قيم عشوائية (Garbage)</span>
<span class="type">int</span> arr1[<span class="num">5</span>];

<span class="com">// 2. تهيئة كاملة</span>
<span class="type">int</span> arr2[<span class="num">5</span>] = {<span class="num">90</span>, <span class="num">85</span>, <span class="num">78</span>, <span class="num">92</span>, <span class="num">88</span>};

<span class="com">// 3. تهيئة جزئية — الباقي = 0</span>
<span class="type">int</span> arr3[<span class="num">5</span>] = {<span class="num">1</span>, <span class="num">2</span>};  <span class="com">// {1,2,0,0,0}</span>

<span class="com">// 4. استدلال الحجم تلقائياً</span>
<span class="type">int</span> arr4[] = {<span class="num">10</span>, <span class="num">20</span>, <span class="num">30</span>};  <span class="com">// size=3</span>

<span class="com">// 5. تهيئة بالصفر</span>
<span class="type">int</span> arr5[<span class="num">100</span>] = {};  <span class="com">// كلها أصفار</span>

<span class="com">// 6. ثنائية الأبعاد</span>
<span class="type">int</span> mat[<span class="num">3</span>][<span class="num">4</span>] = {{<span class="num">1</span>,<span class="num">2</span>,<span class="num">3</span>,<span class="num">4</span>}, {<span class="num">5</span>,<span class="num">6</span>,<span class="num">7</span>,<span class="num">8</span>}};"""))

S(f"""<section><h2>المصفوفة في الذاكرة — مستوى البايت</h2>
<p style="font-size:.72em">لـ <code>int arr[5] = {10, 20, 30, 40, 50}</code> — كل int = 4 بايت:</p>
{memory_row([10,20,30,40,50], addresses=['0x1000','0x1004','0x1008','0x100C','0x1010'], label='الذاكرة المتجاورة (Contiguous Memory)')}
<div class="info-box">الحجم الكلي = 5 × 4 = <strong>20 بايت</strong> متجاورة. هذا يجعل CPU cache يحمّل عدة عناصر دفعة واحدة → أداء عالٍ.</div>
</section>""")

S(f"""<section><h2>حساب العنوان — Pointer Arithmetic</h2>
{pointer_arithmetic_diagram()}
""" + code_block("""<span class="type">int</span> arr[<span class="num">4</span>] = {<span class="num">10</span>, <span class="num">20</span>, <span class="num">30</span>, <span class="num">40</span>};
<span class="type">int</span>* p = arr;       <span class="com">// p يشير لـ arr[0]</span>
cout &lt;&lt; *(p + <span class="num">2</span>);   <span class="com">// 30 — نفس arr[2]</span>
cout &lt;&lt; p[<span class="num">2</span>];       <span class="com">// 30 — صيغة بديلة</span>
<span class="com">// arr[i] ≡ *(arr + i) ≡ i[arr]  (كلها صحيحة!)</span>""") + "</section>")

section("الجزء الرابع", "العمليات على المصفوفات — خطوة بخطوة")

# Linear search steps
S("""<section><h2>البحث الخطي (Linear Search)</h2>
<div class="highlight-box">الفكرة: افحص كل عنصر من البداية حتى النهاية. التعقيد: <span class="complexity">O(n)</span> أسوأ حالة.</div>""" +
code_block("""<span class="type">int</span> <span class="fn">linearSearch</span>(<span class="type">int</span> arr[], <span class="type">int</span> n, <span class="type">int</span> key) {
    <span class="kw">for</span> (<span class="type">int</span> i = <span class="num">0</span>; i &lt; n; i++)
        <span class="kw">if</span> (arr[i] == key) <span class="kw">return</span> i;
    <span class="kw">return</span> -<span class="num">1</span>;
}""") + "</section>")

for arr, hl, desc in linear_search_steps(30):
    hl_html = memory_row(arr, highlight=hl, label=desc)
    S(f"<section><h2>البحث الخطي — تتبّع</h2>{hl_html}<p class='slide-caption'>المصفوفة: {arr} — البحث عن 30</p></section>")

# Binary search
S("""<section><h2>البحث الثنائي (Binary Search)</h2>
<div class="highlight-box">الفكرة: قسّم المساحة إلى نصفين في كل خطوة. <strong>يتطلب مصفوفة مرتبة!</strong> التعقيد: <span class="complexity">O(log n)</span></div>
<div class="analogy-box"><strong>تشبيه:</strong> البحث عن كلمة في قاموس — تفتح في المنتصف، إذا الكلمة قبلها تبحث في النصف الأول، وإلا الثاني. كل خطوة تُلغي نصف الكتاب!</div>""" +
code_block("""<span class="type">int</span> <span class="fn">binarySearch</span>(<span class="type">int</span> arr[], <span class="type">int</span> n, <span class="type">int</span> key) {
    <span class="type">int</span> lo = <span class="num">0</span>, hi = n - <span class="num">1</span>;
    <span class="kw">while</span> (lo &lt;= hi) {
        <span class="type">int</span> mid = lo + (hi - lo) / <span class="num">2</span>;  <span class="com">// تجنّب overflow</span>
        <span class="kw">if</span> (arr[mid] == key) <span class="kw">return</span> mid;
        <span class="kw">if</span> (arr[mid] &lt; key) lo = mid + <span class="num">1</span>;
        <span class="kw">else</span> hi = mid - <span class="num">1</span>;
    }
    <span class="kw">return</span> -<span class="num">1</span>;
}""") + "</section>")

for arr, mid, lo, hi, desc in binary_search_steps(23):
    cells = []
    for i, v in enumerate(arr):
        cls = " hl" if i == mid else ""
        if i < lo or i > hi:
            cls += '" style="opacity:.35"'
        cells.append(f'<div class="memory-cell{cls}"><span class="index">[{i}]</span><span class="value">{v}</span></div>')
    grid = f'<div class="memory-grid">{"".join(cells)}</div>'
    S(f"<section><h2>البحث الثنائي — تتبّع</h2><p class='diagram-label'>{desc}</p>{grid}</section>")

# Insertion frames
S("""<section><h2>الإدراج (Insertion) — الفكرة</h2>
<div class="highlight-box">لإدراج عنصر في موقع <em>i</em>: ① أزح كل العناصر من <em>i</em> إلى النهاية خطوة لليمين ② ضع القيمة الجديدة في <em>i</em>. التعقيد: <span class="complexity">O(n)</span></div>
<div class="warn-box">في مصفوفة ثابتة الحجم: إذا كانت ممتلئة لا يمكن الإدراج! Vector يتوسّع تلقائياً.</div></section>""")

for arr, hl, desc in insertion_frames():
    S(f"<section><h2>الإدراج — خطوة بخطوة</h2>{memory_row(arr, highlight=hl, label=desc)}</section>")

# Deletion frames
S("""<section><h2>الحذف (Deletion) — الفكرة</h2>
<div class="highlight-box">لحذف عنصر في موقع <em>i</em>: ① أزح كل العناصر بعد <em>i</em> خطوة لليسار ② قلّل العداد <em>n</em>. التعقيد: <span class="complexity">O(n)</span></div></section>""")

for arr, hl, desc in deletion_frames():
    S(f"<section><h2>الحذف — خطوة بخطوة</h2>{memory_row(arr, highlight=hl, label=desc)}</section>")

# Bubble sort
S("""<section><h2>Bubble Sort — الفكرة</h2>
<div class="highlight-box">قارن كل عنصرين متجاورين، إذا كانا بترتيب خاطئ بدّلهما. كرّر حتى لا يبقى تبديل. أكبر عنصر "يفقاع" للنهاية كل جولة.</div>
<p>التعقيد: <span class="complexity">O(n²)</span> زمن | <span class="complexity">O(1)</span> ذاكرة | <strong>Stable</strong></p></section>""")

for arr, hl, desc in bubble_sort_frames():
    hl_val = hl if isinstance(hl, list) else ([hl] if hl is not None else None)
    if hl_val and len(hl_val) == 2:
        cells = []
        for i, v in enumerate(arr):
            cls = " hl" if i in hl_val else ""
            cells.append(f'<div class="memory-cell{cls}"><span class="index">[{i}]</span><span class="value">{v}</span></div>')
        grid = f'<div class="memory-grid">{"".join(cells)}</div>'
    else:
        grid = memory_row(arr, highlight=hl_val)
    S(f"<section><h2>Bubble Sort — الجولة 1</h2><p class='diagram-label'>{desc}</p>{grid}</section>")

S("""<section><h2>ملخص عمليات المصفوفة</h2>
<table><thead><tr><th>العملية</th><th>الوصف</th><th>زمن</th><th>ذاكرة</th><th>ملاحظة</th></tr></thead>
<tbody>
<tr><td>Access</td><td>arr[i]</td><td class="complexity">O(1)</td><td>O(1)</td><td>أقوى ميزة</td></tr>
<tr><td>Search (linear)</td><td>فحص تسلسلي</td><td class="complexity">O(n)</td><td>O(1)</td><td>أي ترتيب</td></tr>
<tr><td>Search (binary)</td><td>تقسيم ثنائي</td><td class="complexity">O(log n)</td><td>O(1)</td><td>مرتبة فقط</td></tr>
<tr><td>Insert</td><td>إزاحة + إدراج</td><td class="complexity">O(n)</td><td>O(1)</td><td>حجم ثابت!</td></tr>
<tr><td>Delete</td><td>إزاحة + تقليل</td><td class="complexity">O(n)</td><td>O(1)</td><td>—</td></tr>
<tr><td>Sort</td><td>Bubble/Selection</td><td class="complexity">O(n²)</td><td>O(1)</td><td>بسيط لكن بطيء</td></tr>
</tbody></table></section>""")

section("الجزء الخامس", "المصفوفات ثنائية الأبعاد والمقارنات")

S(f"""<section><h2>المصفوفات 2D — الصفوف والأعمدة</h2>
{matrix_2d_diagram()}
""" + code_block("""<span class="type">int</span> matrix[<span class="num">3</span>][<span class="num">4</span>];
<span class="com">// العنوان: &amp;matrix[i][j] = base + (i * cols + j) * sizeof(int)</span>
matrix[<span class="num">1</span>][<span class="num">1</span>] = <span class="num">6</span>;  <span class="com">// الصف 1، العمود 1</span>""") + "</section>")

S("""<section><h2>Array vs std::vector — مقارنة بصرية</h2>
<div class="compare-visual">
<div class="compare-card bad"><strong>C-Array</strong><ul>
<li>حجم ثابت — لا يتوسّع</li><li>Stack — سريع لكن محدود</li>
<li>لا فحص حدود</li><li>يتدهور لمؤشر عند التمرير</li></ul></div>
<div class="compare-card good"><strong>std::vector</strong><ul>
<li>حجم ديناميكي — push_back</li><li>Heap — مرن</li>
<li>at() يفحص الحدود</li><li>يدعم copy, move, iterators</li></ul></div>
</div>""" + code_block("""<span class="kw">#include</span> <span class="str">&lt;vector&gt;</span>
vector&lt;<span class="type">int</span>&gt; v = {<span class="num">1</span>, <span class="num">2</span>, <span class="num">3</span>};
v.<span class="fn">push_back</span>(<span class="num">4</span>);           <span class="com">// {1,2,3,4}</span>
v.<span class="fn">pop_back</span>();              <span class="com">// {1,2,3}</span>
cout &lt;&lt; v.<span class="fn">size</span>();          <span class="com">// 3</span>
cout &lt;&lt; v.<span class="fn">at</span>(<span class="num">10</span>);          <span class="com">// exception!</span>""") + "</section>")

S("""<section><h2>Selection Sort — خطوة بخطوة</h2>
<div class="highlight-box">في كل جولة: ابحث عن <strong>أصغر عنصر</strong> في الجزء غير المرتب وضعه في موضعه. التعقيد: <span class="complexity">O(n²)</span></div>
""" + memory_row([12, 25, 64, 22, 11], highlight=4, label="الجولة 1: أصغر عنصر = 11 في الموضع 4 → تبديل مع arr[0]") + """
""" + memory_row([11, 25, 64, 22, 12], highlight=[1,2,3,4], label="الجولة 2: أصغر في الباقي = 12 → تبديل مع arr[1]") + """
<p class="slide-caption">أفضل من Bubble: عدد التبديلات أقل (O(n) swaps كحد أقصى)</p></section>""")

S("""<section><h2>تمرير المصفوفة للدوال — مشكلة شائعة</h2>
<div class="warn-box">عند تمرير <code>int arr[]</code> لدالة، تتحول إلى <strong>مؤشر</strong> — <code>sizeof(arr)</code> داخل الدالة = 8 (حجم المؤشر) وليس حجم المصفوفة!</div>
""" + code_block("""<span class="type">void</span> <span class="fn">printArray</span>(<span class="type">int</span> arr[], <span class="type">int</span> n) {  <span class="com">// مرّر n دائماً!</span>
    <span class="kw">for</span> (<span class="type">int</span> i = <span class="num">0</span>; i &lt; n; i++)
        cout &lt;&lt; arr[i] &lt;&lt; <span class="str">" "</span>;
}

<span class="type">int</span> data[] = {<span class="num">1</span>,<span class="num">2</span>,<span class="num">3</span>,<span class="num">4</span>,<span class="num">5</span>};
<span class="fn">printArray</span>(data, <span class="kw">sizeof</span>(data)/<span class="kw">sizeof</span>(data[<span class="num">0</span>]));  <span class="com">// 5</span>

<span class="com">// أو الأفضل: std::array أو vector</span>
<span class="kw">void</span> <span class="fn">printVec</span>(<span class="kw">const</span> vector&lt;<span class="type">int</span>&gt;&amp; v) {
    <span class="kw">for</span> (<span class="type">int</span> x : v) cout &lt;&lt; x &lt;&lt; <span class="str">" "</span>;
}""") + """
<div class="flow-steps">
<span class="flow-step">int arr[5]</span><span class="flow-arrow">→</span>
<span class="flow-step">int* (مؤشر)</span><span class="flow-arrow">→</span>
<span class="flow-step">الدالة</span>
</div></section>""")

S("""<section><h2>لماذا المصفوفة سريعة؟ — Cache Locality</h2>
<div class="analogy-box"><strong>تشبيه:</strong> CPU Cache = طاولة صغيرة بجانبك. المصفوفة = كتب مرتبة على الرف — تحمّل عدة كتب دفعة واحدة (Cache Line ≈ 64 بايت = 16 int). القائمة المترابطة = كتب موزّعة في المدينة — كل كتاب يحتاج رحلة منفصلة!</div>
<div class="two-columns">
<div><h3>Array ✓</h3><ul style="font-size:.7em"><li>عناصر متجاورة</li><li>Prefetching تلقائي</li><li>أداء عالٍ في الحلقات</li></ul></div>
<div><h3>Linked List ✗</h3><ul style="font-size:.7em"><li>عقد مبعثرة في Heap</li><li>Cache miss في كل خطوة</li><li>بطيء رغم O(1) إدراج</li></ul></div>
</div></section>""")

S("""<section><h2>تمرين 3: دمج مصفوفتين مرتبتين</h2>
<div class="two-columns">
<div><p class="diagram-label">A:</p>""" + memory_row([1,3,5,7]) + """</div>
<div><p class="diagram-label">B:</p>""" + memory_row([2,4,6,8]) + """</div>
</div>
<p class="diagram-label">النتيجة:</p>""" + memory_row([1,2,3,4,5,6,7,8]) + code_block("""<span class="type">void</span> <span class="fn">merge</span>(<span class="type">int</span> a[], <span class="type">int</span> na, <span class="type">int</span> b[], <span class="type">int</span> nb, <span class="type">int</span> res[]) {
    <span class="type">int</span> i=<span class="num">0</span>, j=<span class="num">0</span>, k=<span class="num">0</span>;
    <span class="kw">while</span> (i &lt; na &amp;&amp; j &lt; nb)
        res[k++] = (a[i] &lt;= b[j]) ? a[i++] : b[j++];
    <span class="kw">while</span> (i &lt; na) res[k++] = a[i++];
    <span class="kw">while</span> (j &lt; nb) res[k++] = b[j++];
}
<span class="com">// O(n+m) — أساس Merge Sort</span>""") + "</section>""")

S("""<section><h2>تمرين 4: تحقق Palindrome</h2>
""" + memory_row([1,2,3,2,1], label="مصفوفة Palindrome — تقرأ نفسها من اليمين واليسار") + code_block("""<span class="type">bool</span> <span class="fn">isPalindrome</span>(<span class="type">int</span> arr[], <span class="type">int</span> n) {
    <span class="type">int</span> l = <span class="num">0</span>, r = n - <span class="num">1</span>;
    <span class="kw">while</span> (l &lt; r) {
        <span class="kw">if</span> (arr[l] != arr[r]) <span class="kw">return false</span>;
        l++; r--;
    }
    <span class="kw">return true</span>;
}
<span class="com">// O(n) زمن | O(1) ذاكرة — مؤشران من الطرفين</span>""") + "</section>""")

section("الجزء السادس", "أخطاء شائعة وتمارين")

S("""<section><h2>أخطاء شائعة — مع رسوم</h2>
<div class="two-columns">
<div>
<h3>① تجاوز الحدود</h3>
""" + memory_row(['?','?','?','?','?'], indices=['0','1','2','3','4'], label='arr[5] — الفهارس 0→4 فقط!') + """
<p style="font-size:.65em;color:var(--stanford-cardinal)"><code>arr[5]</code> = Undefined Behavior!</p>
</div>
<div>
<h3>② عدم التهيئة</h3>
""" + memory_row(['???','???','???'], label='int arr[3] بدون تهيئة = قيم عشوائية') + """
<p style="font-size:.65em">الحل: <code>int arr[3] = {}</code></p>
</div>
</div>
<ul style="font-size:.7em;margin-top:.5em">
<li>③ تمرير مصفوفة لدالة: <code>sizeof</code> يعطي حجم المؤشر (8) لا المصفوفة</li>
<li>④ مقارنة مصفوفتين بـ <code>==</code> — تقارن العناوين</li>
<li>⑤ Binary Search في مصفوفة غير مرتبة</li>
</ul></section>""")

S("""<section><h2>تمرين 1: عكس المصفوفة In-Place</h2>
<div class="two-columns">
<div><p class="diagram-label">قبل:</p>""" + memory_row([1,2,3,4,5]) + """</div>
<div><p class="diagram-label">بعد:</p>""" + memory_row([5,4,3,2,1]) + """</div>
</div>""" + code_block("""<span class="type">void</span> <span class="fn">reverseArray</span>(<span class="type">int</span> arr[], <span class="type">int</span> n) {
    <span class="type">int</span> s = <span class="num">0</span>, e = n - <span class="num">1</span>;
    <span class="kw">while</span> (s &lt; e) {
        <span class="fn">swap</span>(arr[s], arr[e]);
        s++; e--;
    }
}
<span class="com">// O(n) زمن | O(1) ذاكرة — مؤشران من الطرفين</span>""") + "</section>")

S("""<section><h2>تمرين 2: العنصر الأكثر تكراراً</h2>""" + code_block("""<span class="type">int</span> <span class="fn">majorityElement</span>(<span class="type">int</span> arr[], <span class="type">int</span> n) {
    <span class="type">int</span> count = <span class="num">0</span>, candidate = arr[<span class="num">0</span>];
    <span class="kw">for</span> (<span class="type">int</span> i = <span class="num">0</span>; i &lt; n; i++) {
        <span class="kw">if</span> (count == <span class="num">0</span>) candidate = arr[i];
        count += (arr[i] == candidate) ? <span class="num">1</span> : -<span class="num">1</span>;
    }
    <span class="kw">return</span> candidate;  <span class="com">// Boyer-Moore O(n) زمن O(1) ذاكرة</span>
}""") + """
<div class="info-box">خوارزمية Boyer-Moore Voting — تمرين كلاسيكي في مقابلات FAANG.</div></section>""")

section("الجزء السابع", "الملخص والمراجع")

S("""<section><h2>ملخص المحاضرة الموسّع</h2>
<ul style="font-size:.75em">
<li>هياكل البيانات = تنظيم البيانات لمعالجة فعّالة — كل مشكلة لها هيكل مناسب</li>
<li>Big-O يقيس النمو — O(1) &lt; O(log n) &lt; O(n) &lt; O(n²)</li>
<li>المصفوفة: متجاورة، O(1) وصول، O(n) إدراج/حذف</li>
<li>البحث الخطي O(n) vs الثنائي O(log n) — الثنائي يتطلب ترتيب</li>
<li>Stack للمتغيرات المحلية، Heap للتخصيص الديناميكي</li>
<li>استخدم <code>vector</code> عندما تحتاج مرونة — Array للحجم الثابت المعروف</li>
</ul>
<div class="highlight-box"><strong>المحاضرة 2:</strong> المكدسات (Stack) — LIFO، التحقق من الأقواس، DFS، تحويل التعابير</div>
</section>""")

S("""<section class="title-slide">
<h1 style="font-size:1.8em;border:none">شكراً لحسن استماعكم</h1>
<p class="subtitle">أسئلة؟ — راجع الشرائح التفاعلية وامرّر بالأسهم</p>
<div class="badge-row"><span>CS 201</span><span>Lecture 1 Deep</span><span>Arrays in C++</span></div>
</section>""")


def build_html():
    body = "\n".join(slides)
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>هياكل البيانات C++ — المحاضرة 1 (موسّعة)</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/reveal.css">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/theme/white.css">
  <link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:wght@400;600;700&family=JetBrains+Mono:wght@400;500&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>{STYLES}</style>
</head>
<body>
  <div class="footer-bar"></div>
  <div class="reveal"><div class="slides">
{body}
  </div></div>
  <script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/reveal.js"></script>
  <script>Reveal.initialize({{ hash:true, slideNumber:'c/t', transition:'slide', rtl:true, width:1280, height:720, margin:0.06 }});</script>
</body>
</html>"""


if __name__ == "__main__":
    html = build_html()
    OUTPUT.write_text(html, encoding="utf-8")
    print(f"Generated {OUTPUT} — {len(slides)} slides")
