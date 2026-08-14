#!/usr/bin/env python3
"""Generate PowerPoint slides for C++ Data Structures Lecture 1."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pathlib import Path

# Stanford / MIT academic colors
NAVY = RGBColor(0x00, 0x32, 0x62)
CARDINAL = RGBColor(0x8C, 0x15, 0x15)
MIT_GRAY = RGBColor(0x8A, 0x8B, 0x8C)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x2E, 0x2D, 0x29)
CODE_BG = RGBColor(0x1E, 0x1E, 0x2E)
GOLD = RGBColor(0xBF, 0xA1, 0x81)
CISCO_BLUE = RGBColor(0x04, 0x9F, 0xD9)

OUTPUT = Path(__file__).parent / "lecture-01-intro-arrays.pptx"


def set_rtl(paragraph):
    """Enable RTL for Arabic text."""
    pPr = paragraph._p.get_or_add_pPr()
    pPr.set("rtl", "1")


def add_title_slide(prs, title, subtitle, course_code="CS 201"):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    # Top accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = CARDINAL
    bar.line.fill.background()

  # Course code
    txBox = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(0.5))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = course_code + " — DATA STRUCTURES & ALGORITHMS"
    p.font.size = Pt(14)
    p.font.color.rgb = CARDINAL
    p.font.name = "Consolas"
    p.alignment = PP_ALIGN.CENTER
    set_rtl(p)

    # Title
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(2.2), Inches(9), Inches(1.5))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.font.name = "Arial"
    p.alignment = PP_ALIGN.CENTER
    set_rtl(p)

    # Subtitle
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(3.8), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(20)
    p.font.color.rgb = MIT_GRAY
    p.font.name = "Arial"
    p.alignment = PP_ALIGN.CENTER
    set_rtl(p)

    # Footer badges
    txBox = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(8), Inches(0.5))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "Stanford Style  |  MIT OpenCourseWare  |  Cisco Academy"
    p.font.size = Pt(11)
    p.font.color.rgb = MIT_GRAY
    p.alignment = PP_ALIGN.CENTER


def add_section_slide(prs, title, subtitle=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = NAVY

    txBox = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1.5))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.font.name = "Arial"
    p.alignment = PP_ALIGN.CENTER
    set_rtl(p)

    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.size = Pt(22)
        p2.font.color.rgb = GOLD
        p2.font.name = "Arial"
        p2.alignment = PP_ALIGN.CENTER
        set_rtl(p2)


def add_content_slide(prs, title, bullets, code=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title bar with accent
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.8), Inches(0.4), Inches(0.08), Inches(0.7))
    accent.fill.solid()
    accent.fill.fore_color.rgb = CARDINAL
    accent.line.fill.background()

    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(8.2), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.font.name = "Arial"
    p.alignment = PP_ALIGN.RIGHT
    set_rtl(p)

    top = Inches(1.2)
    if bullets:
        txBox = slide.shapes.add_textbox(Inches(0.5), top, Inches(9), Inches(2.5 if code else 5))
        tf = txBox.text_frame
        tf.word_wrap = True
        for i, bullet in enumerate(bullets):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = "• " + bullet
            p.font.size = Pt(16)
            p.font.color.rgb = DARK
            p.font.name = "Arial"
            p.alignment = PP_ALIGN.RIGHT
            p.space_after = Pt(8)
            set_rtl(p)
        top = Inches(1.2 + min(len(bullets) * 0.45, 2.8))

    if code:
        code_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.4), top, Inches(9.2), Inches(5.5 - (top / Emu(1) / 914400)))
        code_box.fill.solid()
        code_box.fill.fore_color.rgb = CODE_BG
        code_box.line.fill.background()

        txBox = slide.shapes.add_textbox(Inches(0.6), top + Inches(0.15), Inches(8.8), Inches(4.5))
        tf = txBox.text_frame
        tf.word_wrap = True
        for i, line in enumerate(code.strip().split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = line
            p.font.size = Pt(11)
            p.font.name = "Consolas"
            p.font.color.rgb = RGBColor(0xCD, 0xD6, 0xF4)
            p.alignment = PP_ALIGN.LEFT


def add_table_slide(prs, title, headers, rows):
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.7))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.font.name = "Arial"
    p.alignment = PP_ALIGN.RIGHT
    set_rtl(p)

    cols = len(headers)
    table_shape = slide.shapes.add_table(len(rows) + 1, cols, Inches(0.5), Inches(1.2), Inches(9), Inches(0.4 * (len(rows) + 2)))
    table = table_shape.table

    for j, h in enumerate(headers):
        cell = table.cell(0, j)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        for p in cell.text_frame.paragraphs:
            p.font.color.rgb = WHITE
            p.font.bold = True
            p.font.size = Pt(13)
            p.alignment = PP_ALIGN.CENTER

    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = table.cell(i + 1, j)
            cell.text = val
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(12)
                p.font.color.rgb = DARK
                p.alignment = PP_ALIGN.CENTER


def build():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Title
    add_title_slide(
        prs,
        "هياكل البيانات في لغة C++",
        "المحاضرة الأولى: مقدمة في هياكل البيانات والمصفوفات",
    )

    # Agenda
    add_content_slide(prs, "محتوى المحاضرة", [
        "ما هي هياكل البيانات ولماذا ندرسها؟",
        "تصنيف هياكل البيانات",
        "تعقيد الخوارزميات — مقدمة سريعة (Big-O)",
        "المصفوفات (Arrays) في C++",
        "العمليات على المصفوفات: اجتياز، بحث، إدراج، حذف، ترتيب",
        "المصفوفات ثنائية الأبعاد",
        "تمارين وتطبيقات",
    ])

    # Section 1
    add_section_slide(prs, "الجزء الأول", "مقدمة في هياكل البيانات")

    add_content_slide(prs, "ما هي هياكل البيانات؟", [
        "هيكل البيانات (Data Structure) = طريقة منظمة لتخزين البيانات في الذاكرة",
        "تحدد كيف تُخزَّن العناصر والعلاقات بينها",
        "تحدد العمليات المسموحة: إضافة، حذف، بحث، ترتيب...",
        "اختيار الهيكل المناسب يُسرّع البرنامج ويُقلّل استهلاك الذاكرة",
    ])

    add_content_slide(prs, "لماذا ندرس هياكل البيانات؟", [
        "محركات البحث (Google) — فهرسة وبحث سريع",
        "شبكات التواصل (Facebook Graph) — رسوم بيانية",
        "أنظمة GPS والملاحة — أقصر مسار",
        "قواعد البيانات — فهرسة B-Tree",
        "الذكاء الاصطناعي — أشجار القرار",
        "مقابلات التوظيف — أساسية في كل شركة تقنية",
    ])

    add_table_slide(prs, "هيكل البيانات مقابل النوع المجرد (ADT)", 
        ["المفهوم", "التعريف", "مثال"],
        [
            ["ADT", "الواجهة المنطقية — ماذا يفعل", "Stack: push(), pop()"],
            ["DS", "التنفيذ الفعلي — كيف يُنفَّذ", "Array, Linked List"],
        ])

    add_content_slide(prs, "تصنيف هياكل البيانات", [
        "خطية: Array, Linked List, Stack, Queue",
        "غير خطية: Tree, Graph, Heap",
        "ثابتة الحجم: Array",
        "ديناميكية: Linked List, Vector",
        "وصول عشوائي O(1): Array",
        "وصول تسلسلي O(n): Linked List",
    ])

    add_table_slide(prs, "تعقيد الخوارزميات — Big-O",
        ["الترميز", "الاسم", "مثال"],
        [
            ["O(1)", "ثابت", "arr[i]"],
            ["O(log n)", "لوغاريتمي", "البحث الثنائي"],
            ["O(n)", "خطي", "البحث الخطي"],
            ["O(n²)", "تربيعي", "Bubble Sort"],
            ["O(2ⁿ)", "أسي", "القوة الغاشمة"],
        ])

    # Section 2
    add_section_slide(prs, "الجزء الثاني", "المصفوفات (Arrays) في C++")

    add_content_slide(prs, "ما هي المصفوفة؟", [
        "هيكل بيانات خطي يخزّن عناصر من نفس النوع",
        "العناصر في مواقع متجاورة في الذاكرة (Contiguous)",
        "الوصول عبر فهرس (Index) يبدأ من 0",
        "حجم ثابت — وصول عشوائي O(1)",
        "أبسط وأهم هيكل بيانات في البرمجة",
    ])

    add_content_slide(prs, "تعريف المصفوفة في C++", [], code="""int arr[5];                          // تعريف فقط
int scores[5] = {90, 85, 78, 92, 88}; // تهيئة
int nums[5] = {1, 2, 3};             // {1,2,3,0,0}
int data[] = {10, 20, 30};           // حجم = 3
int matrix[3][4];                    // 2D array""")

    add_content_slide(prs, "ترتيب المصفوفة في الذاكرة", [
        "العناصر متجاورة: arr[0], arr[1], arr[2]...",
        "العنوان = base_address + index × sizeof(type)",
        "لذلك الوصول لأي عنصر = O(1)",
        "مثال: int arr[5] = {10, 20, 30, 40, 50}",
        "العناوين: 0x1000, 0x1004, 0x1008, 0x100C, 0x1010",
    ])

    add_content_slide(prs, "الوصول والتعديل", [], code="""int arr[5] = {10, 20, 30, 40, 50};
cout << arr[2];     // 30
arr[2] = 99;        // تعديل

for (int i = 0; i < 5; i++)
    cout << arr[i] << " ";
// Output: 10 20 99 40 50""")

    # Section 3
    add_section_slide(prs, "الجزء الثالث", "العمليات على المصفوفات")

    add_content_slide(prs, "البحث الخطي والثنائي", [], code="""// Linear Search — O(n)
int linearSearch(int arr[], int n, int key) {
    for (int i = 0; i < n; i++)
        if (arr[i] == key) return i;
    return -1;
}

// Binary Search — O(log n) — يتطلب ترتيب!
int binarySearch(int arr[], int n, int key) {
    int lo = 0, hi = n - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (arr[mid] == key) return mid;
        if (arr[mid] < key) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}""")

    add_content_slide(prs, "الإدراج والحذف", [], code="""// Insert at position — O(n)
void insertAt(int arr[], int& n, int pos, int val) {
    for (int i = n; i > pos; i--)
        arr[i] = arr[i - 1];
    arr[pos] = val;
    n++;
}

// Delete at position — O(n)
void deleteAt(int arr[], int& n, int pos) {
    for (int i = pos; i < n - 1; i++)
        arr[i] = arr[i + 1];
    n--;
}""")

    add_content_slide(prs, "Bubble Sort", [], code="""void bubbleSort(int arr[], int n) {
    for (int i = 0; i < n - 1; i++)
        for (int j = 0; j < n - i - 1; j++)
            if (arr[j] > arr[j + 1])
                swap(arr[j], arr[j + 1]);
}
// Time: O(n²)  |  Space: O(1)""")

    add_table_slide(prs, "ملخص عمليات المصفوفة",
        ["العملية", "التعقيد الزمني"],
        [
            ["الوصول arr[i]", "O(1)"],
            ["البحث الخطي", "O(n)"],
            ["البحث الثنائي", "O(log n)"],
            ["الإدراج", "O(n)"],
            ["الحذف", "O(n)"],
            ["الترتيب", "O(n²)"],
        ])

    add_content_slide(prs, "المصفوفات ثنائية الأبعاد", [], code="""int matrix[3][4] = {
    {1,  2,  3,  4},
    {5,  6,  7,  8},
    {9, 10, 11, 12}
};

for (int i = 0; i < 3; i++) {
    for (int j = 0; j < 4; j++)
        cout << matrix[i][j] << "\\t";
    cout << endl;
}
// Row-Major: matrix[i][j] at i*cols + j""")

    add_content_slide(prs, "أخطاء شائعة", [
        "تجاوز الحدود: arr[5] في مصفوفة حجمها 5 (الفهارس 0-4)",
        "عدم تهيئة المصفوفة — قيم عشوائية",
        "نسيان أن الفهرس يبدأ من 0",
        "تمرير مصفوفة لدالة بدون الحجم",
        "البحث الثنائي في مصفوفة غير مرتبة",
    ])

    add_content_slide(prs, "تمارين للتطبيق", [
        "احسب المجموع والمتوسط والأكبر والأصغر",
        "اعكس المصفوفة In-place",
        "ابحث عن العنصر الثاني الأكبر",
        "احذف التكرارات من مصفوفة مرتبة",
        "ادمج مصفوفتين مرتبتين",
        "تحقق إن كانت Palindrome",
    ])

    add_content_slide(prs, "ملخص المحاضرة", [
        "هياكل البيانات تنظّم البيانات لمعالجة فعّالة",
        "المصفوفة: عناصر متجاورة، وصول O(1)",
        "الإدراج والحذف مكلفان O(n)",
        "استخدم std::vector للحجم الديناميكي",
        "المحاضرة القادمة: المكدسات (Stacks)",
    ])

    # Thank you
    add_title_slide(prs, "شكراً لحسن استماعكم", "أسئلة؟")

    prs.save(OUTPUT)
    print(f"Saved: {OUTPUT} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
