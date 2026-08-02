#!/usr/bin/env python3
"""Generate complete Java OOP Obsidian vault — self-contained generator."""
import os
from pathlib import Path

VAULT = Path("/workspace/Java OOP")
FILE_COUNT = 0


def w(path, content):
    global FILE_COUNT
    full = VAULT / path
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(content, encoding="utf-8")
    FILE_COUNT += 1


def wl(path, title, body, tags=None, aliases=None):
  """Write a simple markdown page."""
  fm = "---\n"
  if tags:
    fm += f"tags: {tags}\n"
  if aliases:
    fm += f"aliases: {aliases}\n"
  fm += "---\n\n"
  w(path, fm + f"# {title}\n\n{body}")


def lesson_md(ch_num, ch_folder, lesson_num, title, intro, idea, problem, mistakes, practices,
              examples_block, ascii_art, uml, comparisons, questions, exercises, solutions,
              related_links="", prev_link="", next_link=""):
    nav = ""
    if prev_link or next_link:
        nav = "\n---\n\n"
        if prev_link:
            nav += f"← {prev_link}  "
        if next_link:
            nav += f"  {next_link} →"
    related = f"\n\n## روابط ذات صلة\n\n{related_links}\n" if related_links else ""
    return f"""---
tags: [chapter-{ch_num:02d}, lesson, java, oop]
aliases: [{title}]
---

# {title}

> الفصل: [[{ch_folder}/00 - فهرس الفصل|{ch_folder}]]

---

## شرح مبسط

{intro}

---

## الفكرة

{idea}

---

## المشكلة التي يحلها

{problem}

---

## الأخطاء الشائعة

{mistakes}

---

## أفضل الممارسات

{practices}

---

## أمثلة كثيرة

{examples_block}

---

## رسومات ASCII

```
{ascii_art}
```

---

## UML بسيط

```
{uml}
```

---

## مقارنات

{comparisons}

---

## أسئلة

{questions}

---

## تمارين

{exercises}

---

## حلول

{solutions}
{related}{nav}

#java #oop #chapter-{ch_num:02d}
"""


def chapter_index(ch_num, ch_folder, ch_title_en, ch_title_ar, lessons, extra_links=""):
    rows = "\n".join(
        f"| {i+1} | [[{ch_folder}/{fn}|{title}]] |" for i, (fn, title) in enumerate(lessons)
    )
    quiz_link = f"[[Quizzes/اختبار الفصل {ch_num:02d} - {ch_title_en}|اختبار الفصل {ch_num:02d}]]"
    return f"""---
tags: [chapter-{ch_num:02d}, index]
aliases: [فهرس {ch_title_ar}]
---

# فهرس الفصل {ch_num:02d}: {ch_title_ar}

> {ch_title_en} — {ch_title_ar}

---

## دروس هذا الفصل

| # | الدرس |
|---|-------|
{rows}

---

## بعد إنهاء الفصل

- {quiz_link}
- [[Flashcards/بطاقات الفصل {ch_num:02d}|بطاقات مراجعة]]
- [[Cheat Sheets/ملخص الفصل {ch_num:02d}|ملخص سريع]]

{extra_links}

---

[[00 Dashboard/00 - الرئيسية|← العودة للوحة الرئيسية]]

#chapter-{ch_num:02d} #index
"""


# ═══════════════════════════════════════════════════════════════════════════════
# CHAPTER LESSON DATA
# ═══════════════════════════════════════════════════════════════════════════════

CHAPTERS = [
    {
        "num": 1, "folder": "01 Java Basics Review", "en": "Java Basics Review", "ar": "مراجعة أساسيات Java",
        "lessons": [
            ("01 - المتغيرات Variables", "المتغيرات Variables في Java",
             "المتغير **Variable** هو مكان مسمّى في الذاكرة يخزّن قيمة يمكن تغييرها أثناء تشغيل البرنامج. في Java يجب تحديد **Data Type** قبل الاستخدام.",
             "كل متغير له **اسم** (identifier) و**نوع** (type) و**قيمة** (value). الاسم يشير إلى موقع في الذاكرة؛ النوع يحدد حجم التخزين والعمليات المسموحة.",
             "بدون متغيرات، لا يمكن للبرنامج تذكر البيانات بين الأسطر. المتغيرات تسمح بتخزين أرقام الطلاب، الأسماء، الحالات، والنتائج الحسابية.",
             """1. استخدام متغير دون تهيئة (initialization) في السياقات التي تتطلب قيمة مبدئية.
2. اختيار `float` بدل `double` للدقة العالية.
3. تسمية متغيرات بأسماء غير واضحة مثل `x`, `temp`.
4. إعادة تعريف متغير بنفس الاسم في نفس النطاق (scope).
5. استخدام `var` دون فهم النوع المستنتج.""",
             """- استخدم أسماء وصفية: `studentCount` بدل `n`.
- اختر النوع الأنسب: `int` للأعداد الصحيحة، `double` للكسور.
- عيّن قيمة ابتدائية عند الإعلان إن أمكن.
- التزم بـ **camelCase** لأسماء المتغيرات.
- استخدم `final` للثوابت التي لا تتغير.""",
             """### مثال 1: إعلان وتهيئة

```java
public class VariablesDemo {
    public static void main(String[] args) {
        int age = 20;              // عمر الطالب
        double gpa = 3.75;         // المعدل التراكمي
        char grade = 'A';          // الدرجة
        boolean isEnrolled = true; // هل مسجّل؟
        String name = "أحمد";      // الاسم (Reference type)

        System.out.println(name + " عمره " + age + " ومعدله " + gpa);
    }
}
```

### مثال 2: الثوابت final

```java
public class Constants {
    public static void main(String[] args) {
        final int MAX_STUDENTS = 100;  // ثابت — لا يُعاد تعيينه
        final double PI = 3.14159;
        // MAX_STUDENTS = 200; // خطأ compile-time
    }
}
```

### مثال 3: var (Java 10+)

```java
var count = 42;        // يُستنتج int
var message = "مرحبا"; // يُستنتج String
// var x; // خطأ — يجب تهيئة var
```""",
             """  الذاكرة (Stack)
  ┌─────────────┬─────────┐
  │   age       │   20    │
  ├─────────────┼─────────┤
  │   gpa       │  3.75   │
  ├─────────────┼─────────┤
  │ isEnrolled  │  true   │
  └─────────────┴─────────┘""",
             """┌──────────────────┐
│  VariablesDemo   │
├──────────────────┤
│ - age: int       │
│ - gpa: double    │
│ - name: String   │
├──────────────────┤
│ + main()         │
└──────────────────┘""",
             """| المفهوم | الوصف |
|---------|-------|
| Primitive | قيم مباشرة: int, double, boolean... |
| Reference | مرجع لكائن: String, arrays, objects |
| final | مرجع/قيمة لا تُعاد تعيينها |
| var | استنتاج النوع من القيمة |""",
             """1. ما الفرق بين `int` و `Integer`؟
2. لماذا لا يمكن استخدام `var` كحقل class؟
3. ما معنى `final` مع متغير reference؟
4. اشرح مفهوم scope للمتغير المحلي.""",
             """1. أنشئ برنامجًا يحسب مساحة مستطيل (الطول والعرض متغيران).
2. عرّف ثوابت لأسماء أيام الأسبوع واطبع يومًا عشوائيًا.
3. استخدم `var` في ثلاثة إعلانات مختلفة واذكر الأنواع المستنتجة.""",
             """```java
// تمرين 1
public class RectangleArea {
    public static void main(String[] args) {
        double length = 5.0;
        double width = 3.0;
        double area = length * width;
        System.out.println("المساحة: " + area);
    }
}
```"""),

            ("02 - أنواع البيانات Data Types", "أنواع البيانات Data Types",
             "Java تقسم الأنواع إلى **Primitive Types** (8 أنواع أساسية) و **Reference Types** (Objects, Arrays, Interfaces).",
             "كل نوع يحدد نطاق القيم والعمليات. الـ Primitives تُخزّن القيمة مباشرة؛ الـ References تخزّن عنوان الكائن في الـ Heap.",
             "اختيار النوع الصحيح يمنع overflow، يوفر ذاكرة، ويجعل الكود آمنًا نوعيًا (type-safe).",
             """1. استخدام `byte` دون حاجة حقيقية.
2. مقارنة Strings بـ `==` بدل `.equals()`.
3. تجاهل Unicode في `char`.
4. عدم معرفة نطاق `int` (-2^31 إلى 2^31-1).
5. الخلط بين widening و narrowing conversion.""",
             """- استخدم `int` افتراضيًا للأعداد الصحيحة.
- استخدم `long` مع اللاحقة `L` للأعداد الكبيرة.
- استخدم `BigDecimal` للمال بدقة.
- افهم **Autoboxing** و **Unboxing**.
- راجع [[Comparisons/Primitive vs Reference|Primitive vs Reference]].""",
             """```java
public class DataTypesDemo {
    public static void main(String[] args) {
        byte b = 127;
        short s = 32000;
        int i = 2_000_000_000;   // underscore للقراءة
        long l = 9_223_372_036_854_775_807L;
        float f = 3.14f;
        double d = 3.14159265359;
        char c = 'ج';
        boolean flag = false;

        // Reference types
        String text = "Java OOP";
        Integer boxed = 42;  // Autoboxing

        System.out.println(text.length());
    }
}
```""",
             """Primitive Types (8)
byte ─ short ─ int ─ long
      float ─ double
      char, boolean

Reference → Heap (Objects)""",
             """<<primitive>>
byte
short
int
long
float
double
char
boolean""",
             """| النوع | الحجم | مثال استخدام |
|-------|-------|--------------|
| int | 4 bytes | العدادات |
| double | 8 bytes | الحسابات العلمية |
| boolean | 1 bit | الشروط |
| String | variable | النصوص |""",
             """1. اذكر الـ 8 primitive types.
2. ما Autoboxing؟
3. لماذا `3.14` يُعتبر double افتراضيًا؟
4. ما الفرق بين `null` و `0`؟""",
             """1. اكتب برنامجًا يحوّل درجة حرارة من Celsius إلى Fahrenheit.
2. جرّب overflow على `byte` بجمع 127 + 1.
3. قارن `"Java"` بـ `new String("Java")` باستخدام `==` و `.equals()`.""",
             """```java
public class TempConvert {
    public static void main(String[] args) {
        double celsius = 25.0;
        double fahrenheit = (celsius * 9/5.0) + 32;
        System.out.println(celsius + "°C = " + fahrenheit + "°F");
    }
}
```"""),

            ("03 - المعاملات Operators", "المعاملات Operators",
             "المعاملات **Operators** رموز تنفّذ عمليات على operands: حسابية، منطقية، مقارنة، وإسناد.",
             "تُصنّف إلى: Arithmetic (`+`,`-`,`*`,`/`,`%`)، Relational (`==`,`!=`,`<`,`>`)، Logical (`&&`,`||`,`!`)، Assignment (`=`,`+=`)، و Unary (`++`,`--`).",
             "تبسيط التعبيرات الحسابية والمنطقية دون كتابة methods طويلة لكل عملية.",
             """1. استخدام `/` بين intين يعطي قسمة صحيحة.
2. `a = b = c = 5` يسبب ارتباكًا في القراءة.
3. `&&` و `||` لا يقيّمان الطرف الثاني دائمًا (short-circuit).
4. الخلط بين `&` و `&&`.
5. تجاهل أولوية المعاملات (operator precedence).""",
             """- استخدم أقواسًا `()` لتوضيح النية.
- استخدم `Math` للدوال المتقدمة.
- افهم short-circuit في الشروط المركبة.
- لا تُعقّد التعبيرات في سطر واحد.""",
             """```java
public class OperatorsDemo {
    public static void main(String[] args) {
        int a = 10, b = 3;
        System.out.println(a / b);      // 3 — قسمة صحيحة
        System.out.println(a % b);      // 1 — الباقي
        System.out.println(10 / 3.0);   // 3.333 — double

        boolean x = true, y = false;
        System.out.println(x && y);     // false
        System.out.println(x || y);     // true

        int count = 5;
        count += 2;  // count = count + 2
        System.out.println(++count);    // 8
    }
}
```""",
             """  a + b * c
      │   │   │
      │   └───┴── * أولاً
      └────────── + ثانيًا

  short-circuit:
  false && ???  → لا يُقيّم ???
  true  || ???  → لا يُقيّم ???""",
             """Operators ──uses──> Operands
   │
   ├── Arithmetic
   ├── Relational
   └── Logical""",
             """| المعامل | المعنى | ملاحظة |
|---------|--------|--------|
| `==` | يساوي | للـ primitives |
| `.equals()` | يساوي | للـ Objects |
| `%` | باقي القسمة | مفيد للزوجية |
| `?:` | ternary | شرط مختصر |""",
             """1. ما ناتج `7 / 2` و `7.0 / 2`؟
2. اشرح short-circuit evaluation.
3. ما الفرق بين `i++` و `++i`؟
4. متى تستخدم ternary operator؟""",
             """1. اكتب تعبيرًا يحدد إذا كان العدد زوجيًا أم فرديًا.
2. احسب قيمة `x` بعد: `int x = 5; x *= 2 + 3;`
3. استخدم ternary لاختيار الأكبر بين رقمين.""",
             """```java
public class EvenOdd {
    public static void main(String[] args) {
        int n = 7;
        String result = (n % 2 == 0) ? "زوجي" : "فردي";
        System.out.println(n + " " + result);
    }
}
```"""),

            ("04 - التحكم Control Flow", "التحكم في التدفق Control Flow",
             "التحكم في التدفق يوجّه تنفيذ البرنامج: **if-else**، **switch**، **for**، **while**، **do-while**، و **break/continue**.",
             "بدون هياكل تحكم، البرنامج ينفّذ خطًا بخط دون قرارات أو تكرار. هذه الهياكل أساس الخوارزميات.",
             "اتخاذ قرارات (هل الطالب ناجح؟) وتكرار عمليات (معالجة كل عنصر في قائمة).",
             """1. استخدام `=` بدل `==` في if.
2. نسيان `break` في switch (fall-through غير مقصود).
3. حلقات لا نهائية بسبب عدم تحديث متغير الشرط.
4. switch على String دون التعامل مع null.
5. تداخل if عميق (arrow of doom).""",
             """- فضّل switch expression (Java 14+) عندما يناسب.
- استخدم enhanced for للتكرار على collections.
- اجعل شروط if بسيطة؛ استخرج methods.
- تجنب `break` في الحلقات إلا للضرورة.""",
             """```java
public class ControlFlowDemo {
    public static void main(String[] args) {
        int score = 85;
        if (score >= 90) {
            System.out.println("ممتاز");
        } else if (score >= 75) {
            System.out.println("جيد جدًا");
        } else {
            System.out.println("يحتاج تحسين");
        }

        // switch expression
        String day = "Monday";
        int num = switch (day) {
            case "Monday", "Tuesday" -> 1;
            case "Wednesday" -> 2;
            default -> 0;
        };

        for (int i = 1; i <= 5; i++) {
            if (i == 3) continue;
            System.out.print(i + " ");
        }
    }
}
```""",
             """       ┌─── if (cond) ───┐
       │                   │
    true                 false
       │                   │
    block A            block B
       └─────────┬─────────┘
                 ▼
              continue""",
             """[ControlFlow] ──contains──> [if]
              ──contains──> [for]
              ──contains──> [while]""",
             """| الهيكل | الاستخدام |
|--------|-----------|
| if-else | قرارات متفرعة |
| switch | قيم محددة متعددة |
| for | تكرار بعدد معروف |
| while | تكرار بشرط |""",
             """1. ما fall-through في switch؟
2. الفرق بين while و do-while؟
3. متى تستخدم continue؟
4. ما switch expression؟""",
             """1. اطبع جدول ضرب لرقم 7.
2. اكتب برنامجًا يجد أكبر رقم في مصفوفة.
3. استخدم switch لتحويل رقم شهر إلى اسم.""",
             """```java
public class MaxInArray {
    public static void main(String[] args) {
        int[] nums = {3, 9, 1, 7, 5};
        int max = nums[0];
        for (int n : nums) {
            if (n > max) max = n;
        }
        System.out.println("الأكبر: " + max);
    }
}
```"""),
        ],
    },
    {
        "num": 2, "folder": "02 Classes", "en": "Classes", "ar": "الفئات Classes",
        "lessons": [
            ("01 - تعريف Class", "تعريف الـ Class",
             "الـ **Class** هو قالب (blueprint) يصف خصائص وسلوك الكائنات من نفس النوع.",
             "يجمع **Fields** (البيانات) و **Methods** (السلوك) في وحدة واحدة. كل ملف `.java` عام يحتوي class عام واحد بنفس الاسم.",
             "تنظيم الكود حول كيانات العالم الحقيقي (Student, BankAccount) بدل دوال متفرقة.",
             """1. نسيان كلمة `public` للـ class الرئيسي.
2. اسم الملف لا يطابق اسم الـ class.
3. خلط instance fields مع local variables.
4. جعل كل شيء public.
5. class فارغ بلا fields أو methods.""",
             """- class واحد public لكل ملف.
- ابدأ بحقول ثم constructors ثم methods.
- استخدم تعليق JavaDoc للـ APIs العامة.
- راجع [[06 Encapsulation/01 - ما هو Encapsulation|Encapsulation]] لاحقًا.""",
             """```java
/**
 * يمثل طالبًا في النظام الأكاديمي
 */
public class Student {
    // Fields — حالة الكائن
    String name;
    int studentId;
    double gpa;

    // Method — سلوك الكائن
    public void displayInfo() {
        System.out.println("الطالب: " + name + " | المعدل: " + gpa);
    }

    public static void main(String[] args) {
        Student s = new Student();
        s.name = "سارة";
        s.studentId = 1001;
        s.gpa = 3.8;
        s.displayInfo();
    }
}
```""",
             """  Class Student (Blueprint)
  ┌─────────────────────┐
  │ name: String        │
  │ studentId: int      │
  │ gpa: double         │
  ├─────────────────────┤
  │ displayInfo()       │
  └─────────────────────┘
         │
         ▼  new Student()
  Object في الذاكرة""",
             """┌──────────────┐
│   Student    │
├──────────────┤
│ - name       │
│ - studentId  │
│ - gpa        │
├──────────────┤
│ + displayInfo│
└──────────────┘""",
             """| المفهوم | الوصف |
|---------|-------|
| Class | التعريف/القالب |
| Object | نسخة ملموسة |
| Field | متغير داخل class |
| Method | دالة داخل class |""",
             """1. ما الفرق بين class و object؟
2. لماذا يجب تطابق اسم الملف مع class؟
3. ما default access modifier للـ fields؟""",
             """1. أنشئ class `Book` بحقول title, author, price.
2. أضف method لطباعة تفاصيل الكتاب.
3. أنشئ كائنين مختلفين من نفس class.""",
             """```java
public class Book {
    String title;
    String author;
    double price;

    void printDetails() {
        System.out.println(title + " — " + author + " (" + price + " ر.س)");
    }
}
```"""),

            ("02 - الحقول Fields", "الحقول Fields",
             "الـ **Fields** (أو instance variables) هي متغيرات تُعلن داخل class وتمثل حالة كل object.",
             "كل object له نسخته الخاصة من الـ fields. تُهيأ بقيم افتراضية (0, false, null) إن لم تُعيَّن.",
             "تخزين بيانات الكائن بشكل دائم طوال حياته.",
             """1. الوصول المباشر للـ fields من خارج class (يُكسر encapsulation).
2. استخدام أسماء fields مطابقة لأسماء parameters.
3. نسيان تهيئة reference fields.
4. static confusion مع instance fields.""",
             """- اجعل fields `private` ووفر accessors.
- استخدم `this.field` عند التمييز عن parameter.
- جمّع fields مترابطة منطقيًا.
- وثّق الوحدات (وحدات المال، الوقت).""",
             """```java
public class BankAccount {
    private String accountNumber;  // رقم الحساب
    private double balance;        // الرصيد

    public void deposit(double amount) {
        if (amount > 0) {
            balance += amount;     // تحديث الحقل
        }
    }

    public double getBalance() {
        return balance;
    }
}
```""",
             """Object 1          Object 2
┌──────────┐       ┌──────────┐
│ balance  │       │ balance  │
│   500    │       │  1200    │
└──────────┘       └──────────┘
  نفس Class — حقول مستقلة""",
             """BankAccount
- accountNumber: String
- balance: double""",
             """| النوع | الوصف |
|-------|-------|
| Instance field | لكل object |
| Local variable | داخل method فقط |
| Parameter | مدخل method |""",
             """1. ما القيم الافتراضية للـ fields؟
2. لماذا private fields أفضل؟
3. كيف يختلف field عن local variable؟""",
             """1. أضف field `createdAt` لـ class Product.
2. أنشئ method يُحدّث field مع validation.
3. اطبع hashCode لكائنين لإظهار استقلال الحقول.""",
             """```java
public class Product {
    private String name;
    private double price;

    public void setPrice(double price) {
        if (price >= 0) this.price = price;
    }
}
```"""),

            ("03 - static", "المتغيرات والدوال static",
             "كلمة **`static`** تعني أن العضو ينتمي للـ **Class** نفسه وليس لنسخة معينة.",
             "الـ static fields تُشارك بين كل objects. الـ static methods تُستدعى بـ `ClassName.method()` دون `new`.",
             "ثوابت مشتركة (MAX_SIZE)، دوال مساعدة (Math.abs)، عدادات للكائنات المُنشأة.",
             """1. الوصول لـ instance field من static method مباشرة.
2. استخدام `this` في static context.
3. جعل كل شيء static «للتبسيط».
4. static mutable state يسبب bugs في التزامن.
5. استدعاء non-static method من static دون object.""",
             """- static للثوابت والutility methods.
- تجنب static mutable globals.
- لا تُفرط في static — يصعّب الاختبار.
- `main` يجب أن تكون static.""",
             """```java
public class Counter {
    static int totalObjects = 0;  // مشترك بين الجميع
    int id;

    public Counter() {
        totalObjects++;           // زيادة العداد المشترك
        id = totalObjects;
    }

    public static int getTotal() {
        return totalObjects;
    }

    public static void main(String[] args) {
        new Counter();
        new Counter();
        System.out.println("العدد: " + Counter.getTotal()); // 2
    }
}
```""",
             """Class Counter
┌─────────────────┐
│ static total=2  │◄── مشترك
└────────┬────────┘
         │
    ┌────┴────┐
    ▼         ▼
  obj1      obj2
  id=1      id=2""",
             """<<static>>
Counter
+ totalObjects: int $
+ getTotal(): int $
─────────────
- id: int""",
             """| static | non-static |
|--------|------------|
| ينتمي للـ class | ينتمي للـ object |
| مرة واحدة في الذاكرة | لكل object نسخة |
| لا يستخدم this | يستخدم this |""",
             """1. لماذا main static؟
2. هل يمكن override static method؟
3. ما static block؟""",
             """1. أنشئ class بـ static constant PI.
2. عدّ الكائنات المُنشأة بـ static counter.
3. اشرح لماذا لا يمكن `this` في static method.""",
             """```java
public class MathUtil {
    public static final double PI = 3.14159;
    public static double circleArea(double r) {
        return PI * r * r;
    }
}
```"""),
        ],
    },
]

def mk_lesson(ch_num, ch_folder, fn, title, topic_en, key_points, code, ascii_art="", uml="",
              compare="", extra_q=""):
    """Build a full lesson from compact specs — still university-level."""
    kp = "\n".join(f"- {p}" for p in key_points)
    mistakes = "\n".join(f"{i+1}. {m}" for i, m in enumerate([
        f"تجاهل الفرق بين compile-time و runtime في سياق {topic_en}.",
        f"خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ {topic_en}.",
        "نسخ كود من الإنترنت دون فهم تدفق التنفيذ.",
        "عدم اختبار الحالات الحدية (edge cases).",
        "إهمال رسائل الخطأ والـ exceptions.",
    ]))
    practices = "\n".join(f"- {p}" for p in [
        f"اقرأ توثيق Oracle/Java عن {topic_en}.",
        "اكتب أمثلة صغيرة وجرّبها في IDE.",
        "ارسم UML أو ASCII قبل كتابة الكود.",
        "اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].",
        "راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.",
    ])
    questions = "\n".join(f"{i+1}. {q}" for i, q in enumerate([
        f"عرّف {topic_en} بلغتك الخاصة.",
        f"متى تستخدم {topic_en} في مشروع حقيقي؟",
        f"ما العلاقة بين {topic_en} و OOP؟",
        "اذكر خطأ شائعًا وكيف تتجنبه.",
    ] + ([extra_q] if extra_q else [])))
    exercises = "\n".join(f"{i+1}. {e}" for i, e in enumerate([
        f"طبّق {topic_en} في class بسيط من عالمك الدراسي.",
        "عدّل المثال لإضافة validation.",
        "اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.",
    ]))
    comparisons = compare or f"| الجانب | التفاصيل |\n|--------|----------|\n| المفهوم | {topic_en} |\n| الأهمية | أساسي في Java OOP |"
    return (fn, title, lesson_md(
        ch_num, ch_folder, 0, title,
        f"في هذا الدرس نتعمّق في **{topic_en}** ({title}). {key_points[0] if key_points else ''}",
        f"**{topic_en}** هو مفهوم محوري في البرمجة كائنية التوجه. {kp}",
        f"بدون فهم {topic_en}، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.",
        mistakes, practices, f"### الكود الأساسي\n\n```java\n{code}\n```",
        ascii_art or f"  [{topic_en}]\n       │\n       ▼\n  Java OOP Core",
        uml or f"┌─────────────┐\n│ {topic_en[:12]:12s}│\n└─────────────┘",
        comparisons, questions, exercises,
        f"```java\n// حل مبسط — راجع الكود أعلاه وعدّله\n{code.split(chr(10))[0] if code else '// solution'}\n```",
    ))


# ── Chapters 03-17 (compact lesson definitions) ──────────────────────────────

MORE_CHAPTERS = [
    (3, "03 Objects", "Objects", "الكائنات Objects", [
        ("01 - إنشاء Objects", "إنشاء الكائنات Object Creation", "Object Creation",
         ["`new ClassName()` يحجز ذاكرة ويستدعي constructor.", "كل object له identity, state, behavior."],
         """public class Car {
    String brand;
    int year;

    public static void main(String[] args) {
        Car c1 = new Car();  // إنشاء كائن جديد
        c1.brand = "Toyota";
        c1.year = 2024;
        System.out.println(c1.brand);
    }
}"""),
        ("02 - المراجع References", "المراجع References", "Reference",
         ["المتغير يحمل عنوانًا وليس الكائن نفسه.", "تعديل عبر مرجع يؤثر على الكائن الأصلي."],
         """public class RefDemo {
    public static void main(String[] args) {
        StringBuilder sb1 = new StringBuilder("Hello");
        StringBuilder sb2 = sb1;  // نفس المرجع
        sb2.append(" World");
        System.out.println(sb1);  // Hello World
    }
}"""),
        ("03 - null والقيم الفارغة", "null والقيم الفارغة", "null",
         ["`null` يعني لا يشير لأي object.", "استدعاء method على null → NullPointerException."],
         """public class NullDemo {
    public static void main(String[] args) {
        String s = null;
        if (s != null) {  // تحقق قبل الاستخدام
            System.out.println(s.length());
        } else {
            System.out.println("القيمة null");
        }
    }
}"""),
    ]),
    (4, "04 Methods", "Methods", "الدوال Methods", [
        ("01 - تعريف Methods", "تعريف الدوال Methods", "Method Definition",
         ["التوقيع: modifiers + return type + name + parameters.", "return ينهي التنفيذ ويعيد قيمة."],
         """public class Calculator {
    public int add(int a, int b) {
        return a + b;  // إرجاع المجموع
    }
    public static void main(String[] args) {
        Calculator calc = new Calculator();
        System.out.println(calc.add(3, 5));
    }
}"""),
        ("02 - Parameters والتمرير", "المعاملات Parameters", "Parameters",
         ["Java: pass-by-value دائمًا.", "للـ objects: قيمة المرجع تُنسخ."],
         """public class ParamDemo {
    static void increment(int x) { x++; }
    static void append(StringBuilder sb) { sb.append("!"); }

    public static void main(String[] args) {
        int n = 5; increment(n);           // n لا يتغير
        StringBuilder sb = new StringBuilder("Hi");
        append(sb); System.out.println(sb); // Hi!
    }
}"""),
        ("03 - Method Overloading", "Method Overloading", "Overloading",
         ["نفس الاسم، معاملات مختلفة.", "يُحل عند compile-time."],
         """public class Printer {
    void print(String s) { System.out.println(s); }
    void print(int n) { System.out.println(n); }
    void print(String s, int times) {
        for (int i = 0; i < times; i++) print(s);
    }
}"""),
        ("04 - Static Methods", "الدوال static", "Static Method",
         ["تُستدعى بدون object.", "لا تصل لـ instance members مباشرة."],
         """public class MathHelper {
    public static double average(double a, double b) {
        return (a + b) / 2.0;
    }
    public static void main(String[] args) {
        System.out.println(MathHelper.average(10, 20));
    }
}"""),
    ]),
    (5, "05 Constructors", "Constructors", "البنّاءات Constructors", [
        ("01 - Constructors الأساسية", "البنّاءات Constructors", "Constructor",
         ["نفس اسم class، بلا return type.", "يُستدعى تلقائيًا مع `new`."],
         """public class Person {
    String name;
    int age;

    public Person(String name, int age) {
        this.name = name;  // ربط المعامل بالحقل
        this.age = age;
    }
}"""),
        ("02 - this keyword", "كلمة this", "this",
         ["`this` يشير للكائن الحالي.", "يُميّز field عن parameter."],
         """public class Account {
    private double balance;
    public Account(double balance) {
        this.balance = balance;
    }
    public void deposit(double amount) {
        this.balance += amount;
    }
}"""),
        ("03 - Constructor Chaining", "تسلسل البنّاءات Chaining", "Constructor Chaining",
         ["`this(...)` يستدعي constructor آخر.", "يجب أن يكون أول سطر."],
         """public class Employee {
    String name;
    int id;
    String dept;

    public Employee(String name) {
        this(name, 0, "General");
    }
    public Employee(String name, int id, String dept) {
        this.name = name;
        this.id = id;
        this.dept = dept;
    }
}"""),
    ]),
    (6, "06 Encapsulation", "Encapsulation", "التغليف Encapsulation", [
        ("01 - ما هو Encapsulation", "ما هو Encapsulation", "Encapsulation",
         ["إخفاء التفاصيل الداخلية.", "الوصول عبر واجهة محكومة."],
         """public class Student {
    private String name;
    private double gpa;

    public String getName() { return name; }
    public void setGpa(double gpa) {
        if (gpa >= 0 && gpa <= 4) this.gpa = gpa;
    }
}"""),
        ("02 - Getters و Setters", "Getters و Setters", "Getter/Setter",
         ["getX يقرأ، setX يكتب مع validation.", "أساس JavaBeans pattern."],
         """public class Product {
    private double price;
    public double getPrice() { return price; }
    public void setPrice(double price) {
        if (price >= 0) this.price = price;
    }
}"""),
        ("03 - Access Modifiers", "معدّلات الوصول Access Modifiers", "Access Modifier",
         ["public, private, protected, package-private.", "private للحقول، public للـ API."],
         """public class BankAccount {
    private double balance;          // private
    public double getBalance() {     // public API
        return balance;
    }
}"""),
    ]),
    (7, "07 Inheritance", "Inheritance", "الوراثة Inheritance", [
        ("01 - ما هو Inheritance", "ما هو Inheritance", "Inheritance",
         ["`extends` لوراثة class.", "الابن يحصل على fields و methods غير private."],
         """public class Animal {
    protected String name;
    public void eat() { System.out.println(name + " يأكل"); }
}
public class Dog extends Animal {
    public void bark() { System.out.println("هاب!"); }
}"""),
        ("02 - super keyword", "كلمة super", "super",
         ["`super()` يستدعي constructor الأب.", "`super.method()` للوصول لنسخة الأب."],
         """public class Vehicle {
    protected int speed;
    public Vehicle(int speed) { this.speed = speed; }
}
public class Car extends Vehicle {
    private int doors;
    public Car(int speed, int doors) {
        super(speed);
        this.doors = doors;
    }
}"""),
        ("03 - Method Overriding", "Method Overriding", "Overriding",
         ["نفس التوقيع في الابن.", "@Override annotation موصى بها."],
         """public class Shape {
    public double area() { return 0; }
}
public class Circle extends Shape {
    private double radius;
    public Circle(double r) { radius = r; }
    @Override
    public double area() { return Math.PI * radius * radius; }
}"""),
    ]),
    (8, "08 Polymorphism", "Polymorphism", "تعدد الأشكال Polymorphism", [
        ("01 - ما هو Polymorphism", "ما هو Polymorphism", "Polymorphism",
         ["كائن واحد، أشكال متعددة.", "Compile-time (overloading) و Runtime (overriding)."],
         """public class PolyDemo {
    public static void main(String[] args) {
        Animal a = new Dog();  // upcasting
        a.speak();  // يُنفّذ نسخة Dog
    }
}
class Animal { void speak() { System.out.println("؟"); } }
class Dog extends Animal { @Override void speak() { System.out.println("نباح"); } }"""),
        ("02 - Upcasting", "التحويل الصاعد Upcasting", "Upcasting",
         ["مرجع أب يشير لكائن ابن.", "آمن ضمنيًا."],
         """Employee emp = new Manager();  // upcasting
emp.work();  // dynamic dispatch"""),
        ("03 - Dynamic Method Dispatch", "الإرسال الديناميكي", "Dynamic Dispatch",
         ["الـ JVM يختار النسخة وقت التشغيل.", "أساس Polymorphism."],
         """Payment p = new CreditCardPayment();
p.process();  // CreditCard implementation"""),
    ]),
    (9, "09 Abstraction", "Abstraction", "التجريد Abstraction", [
        ("01 - ما هو Abstraction", "ما هو Abstraction", "Abstraction",
         ["إظهار الأساس وإخفاء التعقيد.", "مثال: قيادة سيارة دون معرفة المحرك."],
         """public abstract class Database {
    public abstract void connect();
    public void log(String msg) { System.out.println(msg); }
}"""),
        ("02 - مستويات Abstraction", "مستويات التجريد", "Abstraction Levels",
         ["طبقة واجهة، منطق أعمال، بيانات.", "كل طبقة تتجاهل تفاصيل الأخرى."],
         """// واجهة بسيطة
public interface PaymentService {
    boolean pay(double amount);
}
// التفاصيل مخفية في التنفيذ"""),
        ("03 - Abstraction في التصميم", "Abstraction في التصميم", "Design Abstraction",
         ["فصل ما من ماذا.", "يسهّل الاختبار والتبديل."],
         """public class ReportGenerator {
    private DataSource source;  // abstraction
    public String generate() {
        return source.fetchData();
    }
}"""),
    ]),
    (10, "10 Interfaces", "Interfaces", "الواجهات Interfaces", [
        ("01 - ما هي Interface", "ما هي Interface", "Interface",
         ["عقد: methods abstract (قديمًا) + default.", "`implements` للتطبيق."],
         """public interface Drawable {
    void draw();
    default void highlight() {
        System.out.println("تمييز");
    }
}
public class Circle implements Drawable {
    public void draw() { System.out.println("رسم دائرة"); }
}"""),
        ("02 - implements", "implements", "implements",
         ["class يمكنه implements عدة interfaces.", "يجب تنفيذ كل abstract methods."],
         """public class SmartPhone implements Callable, Photographable {
    public void call() { }
    public void takePhoto() { }
}
interface Callable { void call(); }
interface Photographable { void takePhoto(); }"""),
        ("03 - Default Methods", "Default Methods", "Default Method",
         ["method بجسم في interface.", "لا يكسر الكود القديم."],
         """public interface Logger {
    default void logInfo(String msg) {
        System.out.println("[INFO] " + msg);
    }
    void logError(String msg);
}"""),
    ]),
    (11, "11 Abstract Classes", "Abstract Classes", "الفئات المجردة Abstract Classes", [
        ("01 - ما هي Abstract Class", "ما هي Abstract Class", "Abstract Class",
         ["لا يُنشأ منها object.", "يمكن أن تحتوي abstract و concrete methods."],
         """public abstract class Shape {
    protected String color;
    public abstract double area();
    public String getColor() { return color; }
}"""),
        ("02 - Abstract Methods", "Abstract Methods", "Abstract Method",
         ["بلا جسم؛ الابن يُنفّذ.", "يجب override في non-abstract child."],
         """public abstract class Animal {
    public abstract void makeSound();
    public void sleep() { System.out.println("zzz"); }
}"""),
        ("03 - Abstract vs Interface", "Abstract Class vs Interface", "Abstract vs Interface",
         ["abstract: وراثة واحدة + حالة.", "interface: تعدد + عقد."],
         """// راجع [[Comparisons/Interface vs Abstract Class|المقارنة الكاملة]]
public abstract class Vehicle {
    protected int wheels;
    public abstract void start();
}"""),
    ]),
    (12, "12 Packages", "Packages", "الحزم Packages", [
        ("01 - Packages", "الحزم Packages", "Package",
         ["تنظيم classes في namespaces.", "`package com.example.app;` أول سطر."],
         """package com.university.student;

public class Student {
    private String name;
}"""),
        ("02 - import", "import", "import",
         ["استيراد classes من packages أخرى.", "import java.util.*; أو اسم محدد."],
         """import java.util.ArrayList;
import java.util.List;

public class Demo {
    List<String> names = new ArrayList<>();
}"""),
        ("03 - Modularity", "الوحدات Modularity", "Modularity",
         ["فصل concerns.", "إعادة استخدام عبر modules."],
         """// com.bank.core.Account
// com.bank.ui.AccountView
// فصل المنطق عن العرض"""),
    ]),
    (13, "13 Exception Handling", "Exception Handling", "معالجة الاستثناءات", [
        ("01 - try-catch-finally", "try-catch-finally", "try-catch-finally",
         ["try: كود محفوف بالمخاطر.", "catch: معالجة.", "finally: دائمًا يُنفّذ."],
         """public class ExceptionDemo {
    public static void main(String[] args) {
        try {
            int r = 10 / 0;
        } catch (ArithmeticException e) {
            System.out.println("قسمة على صفر!");
        } finally {
            System.out.println("انتهى");
        }
    }
}"""),
        ("02 - أنواع Exceptions", "أنواع Exceptions", "Exception Types",
         ["Checked: يجب معالجتها.", "Unchecked: RuntimeException."],
         """try {
    FileReader fr = new FileReader("missing.txt");
} catch (FileNotFoundException e) {
    e.printStackTrace();
}"""),
        ("03 - Custom Exceptions", "Custom Exceptions", "Custom Exception",
         ["extends Exception أو RuntimeException.", "رسائل واضحة للمجال."],
         """public class InsufficientFundsException extends Exception {
    public InsufficientFundsException(String msg) {
        super(msg);
    }
}
public void withdraw(double amt) throws InsufficientFundsException {
    if (amt > balance) throw new InsufficientFundsException("رصيد غير كافٍ");
}"""),
    ]),
    (14, "14 Collections", "Collections", "المجموعات Collections", [
        ("01 - ArrayList", "ArrayList", "ArrayList",
         ["قائمة ديناميكية.", "get, add, remove بـ index."],
         """import java.util.ArrayList;
ArrayList<String> list = new ArrayList<>();
list.add("Java");
list.add("OOP");
for (String s : list) System.out.println(s);"""),
        ("02 - HashMap", "HashMap", "HashMap",
         ["أزواج key-value.", "O(1) متوسط للبحث."],
         """import java.util.HashMap;
HashMap<String, Integer> scores = new HashMap<>();
scores.put("أحمد", 95);
scores.put("سارة", 88);
System.out.println(scores.get("أحمد"));"""),
        ("03 - HashSet و Iterator", "HashSet و Iterator", "HashSet/Iterator",
         ["Set: عناصر فريدة.", "Iterator للتكرار الآمن."],
         """import java.util.*;
HashSet<Integer> set = new HashSet<>();
set.add(1); set.add(1); // واحد فقط
Iterator<Integer> it = set.iterator();
while (it.hasNext()) System.out.println(it.next());"""),
    ]),
    (15, "15 File Handling", "File Handling", "التعامل مع الملفات", [
        ("01 - File I/O", "File I/O", "File I/O",
         ["java.io.File, FileReader, FileWriter.", "دائمًا أغلق الموارد."],
         """import java.io.*;
try (FileWriter fw = new FileWriter("out.txt")) {
    fw.write("مرحبا Java");
} catch (IOException e) {
    e.printStackTrace();
}"""),
        ("02 - BufferedReader", "BufferedReader", "BufferedReader",
         ["قراءة فعّالة سطرًا بسطر.", "مع try-with-resources."],
         """import java.io.*;
try (BufferedReader br = new BufferedReader(new FileReader("in.txt"))) {
    String line;
    while ((line = br.readLine()) != null) {
        System.out.println(line);
    }
} catch (IOException e) { e.printStackTrace(); }"""),
        ("03 - Paths و Files (NIO)", "Paths و Files", "NIO",
         ["java.nio.file للعمليات الحديثة.", "Files.readAllLines, write."],
         """import java.nio.file.*;
List<String> lines = Files.readAllLines(Paths.get("data.txt"));
Files.write(Paths.get("out.txt"), lines);"""),
    ]),
    (16, "16 Generics", "Generics", "الأنواع العامة Generics", [
        ("01 - مقدمة Generics", "مقدمة Generics", "Generics",
         ["Type safety وقت compile.", "`<T>` placeholder للنوع."],
         """public class Box<T> {
    private T content;
    public void set(T content) { this.content = content; }
    public T get() { return content; }
}
Box<String> strBox = new Box<>();
strBox.set("Hello");"""),
        ("02 - Generic Classes", "Generic Classes", "Generic Class",
         ["class أو interface مع type parameter.", "يمكن تقييد بـ extends."],
         """public class Pair<K, V> {
    private K key;
    private V value;
    public Pair(K key, V value) {
        this.key = key; this.value = value;
    }
}"""),
        ("03 - Wildcards", "Wildcards", "Wildcard",
         ["`? extends T` للقراءة.", "`? super T` للكتابة."],
         """List<? extends Number> nums = new ArrayList<Integer>();
// nums.add(1); // خطأ
Number n = nums.get(0); // مسموح"""),
    ]),
    (17, "17 Lambda Expressions", "Lambda Expressions", "تعابير Lambda", [
        ("01 - Lambda Syntax", "صياغة Lambda", "Lambda",
         ["`(params) -> expression`.", "اختصار anonymous classes."],
         """import java.util.*;
List<String> names = Arrays.asList("Ali", "Sara");
names.forEach(n -> System.out.println(n));
names.sort((a, b) -> a.compareTo(b));"""),
        ("02 - Functional Interfaces", "Functional Interfaces", "Functional Interface",
         ["واجهة بـ abstract method واحد.", "@FunctionalInterface."],
         """@FunctionalInterface
interface Operation {
    int apply(int a, int b);
}
Operation add = (a, b) -> a + b;
System.out.println(add.apply(3, 4));"""),
        ("03 - Stream API", "Stream API", "Stream",
         ["معالجة دفقية للبيانات.", "filter, map, reduce."],
         """import java.util.stream.*;
List<Integer> nums = List.of(1,2,3,4,5);
int sum = nums.stream()
    .filter(n -> n % 2 == 0)
    .mapToInt(Integer::intValue)
    .sum();"""),
    ]),
]


def generate_chapter_from_data(ch):
    """Generate chapter with pre-built lessons (CHAPTERS format)."""
    num = ch["num"]
    folder = ch["folder"]
    lessons_out = []
    for i, lesson_tuple in enumerate(ch["lessons"]):
        fn, title = lesson_tuple[0], lesson_tuple[1]
        parts = lesson_tuple[2:]  # rest are lesson_md args
        prev_l = f"[[{folder}/{ch['lessons'][i-1][0]}|السابق]]" if i > 0 else ""
        next_l = f"[[{folder}/{ch['lessons'][i+1][0]}|التالي]]" if i < len(ch["lessons"]) - 1 else ""
        content = lesson_md(num, folder, i + 1, title, *parts,
                            prev_link=prev_l, next_link=next_l)
        w(f"{folder}/{fn}.md", content)
        lessons_out.append((fn, title))
    extra = f"\n- [[Comparisons/00 - فهرس المقارنات|مقارنات ذات صلة]]"
    w(f"{folder}/00 - فهرس الفصل.md", chapter_index(num, folder, ch["en"], ch["ar"], lessons_out, extra))
    return lessons_out


def generate_compact_chapters():
    for num, folder, en, ar, lesson_specs in MORE_CHAPTERS:
        lessons_out = []
        for spec in lesson_specs:
            fn, title, topic_en, key_points, code = spec
            _, _, content = mk_lesson(num, folder, fn, title, topic_en, key_points, code)
            w(f"{folder}/{fn}.md", content)
            lessons_out.append((fn, title))
        w(f"{folder}/00 - فهرس الفصل.md", chapter_index(num, folder, en, ar, lessons_out))


# ═══════════════════════════════════════════════════════════════════════════════
# MINI PROJECTS
# ═══════════════════════════════════════════════════════════════════════════════

MINI_PROJECTS = {
    "01 - Bank System": {
        "title": "نظام بنكي Bank System",
        "desc": "إدارة حسابات، إيداع، سحب، وتحويل مع Encapsulation و Custom Exceptions.",
        "code": """import java.util.*;

public class BankSystem {
    public static void main(String[] args) throws InsufficientFundsException {
        Bank bank = new Bank();
        Account a1 = bank.createAccount("أحمد", 1000);
        Account a2 = bank.createAccount("سارة", 500);
        a1.transfer(a2, 200);
        System.out.println(a1);
        System.out.println(a2);
    }
}

class Bank {
    private List<Account> accounts = new ArrayList<>();
    private int nextId = 1000;

    public Account createAccount(String name, double initial) {
        Account acc = new Account(nextId++, name, initial);
        accounts.add(acc);
        return acc;
    }
}

class Account {
    private final int id;
    private String holder;
    private double balance;

    public Account(int id, String holder, double balance) {
        this.id = id;
        this.holder = holder;
        this.balance = balance;
    }

    public void deposit(double amount) {
        if (amount <= 0) throw new IllegalArgumentException("مبلغ غير صالح");
        balance += amount;
    }

    public void withdraw(double amount) throws InsufficientFundsException {
        if (amount > balance) throw new InsufficientFundsException("رصيد غير كافٍ");
        balance -= amount;
    }

    public void transfer(Account other, double amount) throws InsufficientFundsException {
        this.withdraw(amount);
        other.deposit(amount);
    }

    @Override
    public String toString() {
        return "حساب #" + id + " — " + holder + ": " + balance + " ر.س";
    }
}

class InsufficientFundsException extends Exception {
    public InsufficientFundsException(String msg) { super(msg); }
}""",
    },
    "02 - Library System": {
        "title": "نظام مكتبة Library",
        "desc": "إدارة كتب، أعضاء، واستعارة مع Inheritance و Collections.",
        "code": """import java.util.*;

public class LibrarySystem {
    public static void main(String[] args) {
        Library lib = new Library();
        lib.addBook(new Book("Java OOP", "Oracle"));
        lib.addBook(new Book("Clean Code", "Martin"));
        Member m = new Member("خالد", 1);
        lib.registerMember(m);
        lib.lendBook("Java OOP", m);
        lib.printStatus();
    }
}

class Library {
    private Map<String, Book> books = new HashMap<>();
    private List<Member> members = new ArrayList<>();

    public void addBook(Book b) { books.put(b.getTitle(), b); }
    public void registerMember(Member m) { members.add(m); }

    public void lendBook(String title, Member m) {
        Book b = books.get(title);
        if (b != null && !b.isBorrowed()) {
            b.setBorrowed(true);
            m.borrowBook(b);
            System.out.println(m.getName() + " استعار " + title);
        }
    }

    public void printStatus() {
        books.values().forEach(b ->
            System.out.println(b.getTitle() + " — " + (b.isBorrowed() ? "مُعار" : "متاح")));
    }
}

class Book {
    private String title, author;
    private boolean borrowed;
    public Book(String title, String author) {
        this.title = title; this.author = author;
    }
    public String getTitle() { return title; }
    public boolean isBorrowed() { return borrowed; }
    public void setBorrowed(boolean b) { borrowed = b; }
}

class Member {
    private String name;
    private int id;
    private List<Book> borrowed = new ArrayList<>();
    public Member(String name, int id) { this.name = name; this.id = id; }
    public String getName() { return name; }
    public void borrowBook(Book b) { borrowed.add(b); }
}""",
    },
    "03 - Hospital System": {
        "title": "نظام مستشفى Hospital",
        "desc": "مرضى، أطباء، مواعيد مع Polymorphism و Abstraction.",
        "code": """import java.util.*;

public class HospitalSystem {
    public static void main(String[] args) {
        Hospital h = new Hospital();
        Doctor d = new Surgeon("د. علي", "جراحة");
        Patient p = new Patient("فاطمة", 35);
        h.scheduleAppointment(d, p, "2026-08-15");
        d.treat(p);
    }
}

class Hospital {
    private List<Appointment> appointments = new ArrayList<>();
    public void scheduleAppointment(Doctor d, Patient p, String date) {
        appointments.add(new Appointment(d, p, date));
        System.out.println("موعد: " + p.getName() + " مع " + d.getName() + " في " + date);
    }
}

abstract class Doctor {
    protected String name, specialty;
    public Doctor(String name, String specialty) {
        this.name = name; this.specialty = specialty;
    }
    public String getName() { return name; }
    public abstract void treat(Patient p);
}

class Surgeon extends Doctor {
    public Surgeon(String name, String spec) { super(name, spec); }
    @Override public void treat(Patient p) {
        System.out.println("جراحة للمريض " + p.getName());
    }
}

class Patient {
    private String name; private int age;
    public Patient(String name, int age) { this.name = name; this.age = age; }
    public String getName() { return name; }
}

class Appointment {
    Doctor doctor; Patient patient; String date;
    Appointment(Doctor d, Patient p, String date) {
        doctor = d; patient = p; this.date = date;
    }
}""",
    },
    "04 - Employee Management": {
        "title": "إدارة موظفين Employee Management",
        "desc": "موظفون بدوام كامل وجزئي مع Inheritance و Interface.",
        "code": """import java.util.*;

public class EmployeeManagement {
    public static void main(String[] args) {
        Company c = new Company();
        c.addEmployee(new FullTimeEmployee("نورة", 8000));
        c.addEmployee(new PartTimeEmployee("يوسف", 50, 80));
        c.printPayroll();
    }
}

interface Payable { double calculateSalary(); }

abstract class Employee implements Payable {
    protected String name;
    public Employee(String name) { this.name = name; }
    public String getName() { return name; }
}

class FullTimeEmployee extends Employee {
    private double monthlySalary;
    public FullTimeEmployee(String name, double salary) {
        super(name); monthlySalary = salary;
    }
    @Override public double calculateSalary() { return monthlySalary; }
}

class PartTimeEmployee extends Employee {
    private double hourlyRate; private int hours;
    public PartTimeEmployee(String name, double rate, int hours) {
        super(name); hourlyRate = rate; this.hours = hours;
    }
    @Override public double calculateSalary() { return hourlyRate * hours; }
}

class Company {
    private List<Employee> employees = new ArrayList<>();
    public void addEmployee(Employee e) { employees.add(e); }
    public void printPayroll() {
        employees.forEach(e ->
            System.out.println(e.getName() + ": " + e.calculateSalary() + " ر.س"));
    }
}""",
    },
    "05 - Student Registration": {
        "title": "تسجيل طلاب Student Registration",
        "desc": "تسجيل مقررات، حساب GPA، مع Encapsulation و HashMap.",
        "code": """import java.util.*;

public class StudentRegistration {
    public static void main(String[] args) {
        Registrar reg = new Registrar();
        Student s = reg.enrollStudent("مريم", 2024001);
        s.registerCourse("CS101", 3, 95);
        s.registerCourse("MATH201", 3, 88);
        System.out.println(s.getName() + " GPA: " + String.format("%.2f", s.getGPA()));
    }
}

class Registrar {
    private Map<Integer, Student> students = new HashMap<>();
    public Student enrollStudent(String name, int id) {
        Student s = new Student(name, id);
        students.put(id, s);
        return s;
    }
}

class Student {
    private String name; private int id;
    private Map<String, CourseGrade> courses = new HashMap<>();

    public Student(String name, int id) { this.name = name; this.id = id; }
    public String getName() { return name; }

    public void registerCourse(String code, int credits, int grade) {
        courses.put(code, new CourseGrade(credits, grade));
    }

    public double getGPA() {
        int totalCredits = 0; double weighted = 0;
        for (CourseGrade cg : courses.values()) {
            totalCredits += cg.credits;
            weighted += cg.grade * cg.credits;
        }
        return totalCredits == 0 ? 0 : weighted / totalCredits;
    }
}

class CourseGrade {
    int credits, grade;
    CourseGrade(int c, int g) { credits = c; grade = g; }
}""",
    },
    "06 - ATM System": {
        "title": "جهاز صراف ATM",
        "desc": "بطاقات، PIN، سحب وإيداع مع Exception Handling.",
        "code": """public class ATMSystem {
    public static void main(String[] args) {
        ATM atm = new ATM();
        Card card = new Card("1234-5678", "1234", 5000);
        try {
            atm.authenticate(card, "1234");
            atm.withdraw(card, 1500);
            atm.deposit(card, 500);
            System.out.println("الرصيد: " + card.getBalance());
        } catch (InvalidPinException | InsufficientFundsException e) {
            System.out.println("خطأ: " + e.getMessage());
        }
    }
}

class ATM {
    public void authenticate(Card card, String pin) throws InvalidPinException {
        if (!card.validatePin(pin)) throw new InvalidPinException("PIN خاطئ");
        System.out.println("تم التحقق");
    }
    public void withdraw(Card card, double amount) throws InsufficientFundsException {
        card.withdraw(amount);
        System.out.println("سحب: " + amount);
    }
    public void deposit(Card card, double amount) {
        card.deposit(amount);
        System.out.println("إيداع: " + amount);
    }
}

class Card {
    private String number, pin; private double balance;
    public Card(String number, String pin, double balance) {
        this.number = number; this.pin = pin; this.balance = balance;
    }
    public boolean validatePin(String p) { return pin.equals(p); }
    public void withdraw(double amt) throws InsufficientFundsException {
        if (amt > balance) throw new InsufficientFundsException("رصيد غير كافٍ");
        balance -= amt;
    }
    public void deposit(double amt) { balance += amt; }
    public double getBalance() { return balance; }
}

class InvalidPinException extends Exception {
    public InvalidPinException(String m) { super(m); }
}
class InsufficientFundsException extends Exception {
    public InsufficientFundsException(String m) { super(m); }
}""",
    },
    "07 - Hotel Reservation": {
        "title": "حجز فندق Hotel Reservation",
        "desc": "غرف، حجوزات، ضيوف مع Composition و ArrayList.",
        "code": """import java.util.*;

public class HotelReservation {
    public static void main(String[] args) {
        Hotel hotel = new Hotel("فندق النخيل");
        hotel.addRoom(new Room(101, "Single", 300));
        hotel.addRoom(new Room(102, "Double", 500));
        Guest g = new Guest("عبدالله", "0501234567");
        hotel.bookRoom(g, 102, "2026-08-10", "2026-08-12");
        hotel.listReservations();
    }
}

class Hotel {
    private String name;
    private List<Room> rooms = new ArrayList<>();
    private List<Reservation> reservations = new ArrayList<>();
    public Hotel(String name) { this.name = name; }
    public void addRoom(Room r) { rooms.add(r); }

    public void bookRoom(Guest g, int roomNum, String checkIn, String checkOut) {
        Room room = rooms.stream().filter(r -> r.getNumber() == roomNum).findFirst().orElse(null);
        if (room != null && room.isAvailable()) {
            Reservation res = new Reservation(g, room, checkIn, checkOut);
            reservations.add(res);
            room.setAvailable(false);
            System.out.println("تم الحجز: غرفة " + roomNum);
        }
    }

    public void listReservations() {
        reservations.forEach(r -> System.out.println(r));
    }
}

class Room {
    private int number; private String type; private double price; private boolean available = true;
    public Room(int n, String t, double p) { number=n; type=t; price=p; }
    public int getNumber() { return number; }
    public boolean isAvailable() { return available; }
    public void setAvailable(boolean a) { available = a; }
}

class Guest {
    private String name, phone;
    public Guest(String name, String phone) { this.name=name; this.phone=phone; }
    public String getName() { return name; }
}

class Reservation {
    private Guest guest; private Room room; private String checkIn, checkOut;
    public Reservation(Guest g, Room r, String in, String out) {
        guest=g; room=r; checkIn=in; checkOut=out;
    }
    @Override public String toString() {
        return guest.getName() + " — غرفة " + room.getNumber() + " (" + checkIn + " إلى " + checkOut + ")";
    }
}""",
    },
    "08 - Online Shopping": {
        "title": "تسوق إلكتروني Online Shopping",
        "desc": "منتجات، سلة، طلبات مع Interface و Lambda.",
        "code": """import java.util.*;
import java.util.stream.*;

public class OnlineShopping {
    public static void main(String[] args) {
        Shop shop = new Shop();
        shop.addProduct(new Product("لابتوب", 3500));
        shop.addProduct(new Product("فأرة", 80));
        shop.addProduct(new Product("لوحة مفاتيح", 200));

        Cart cart = new Cart();
        cart.add(shop.findProduct("لابتوب"));
        cart.add(shop.findProduct("فأرة"));

        Order order = cart.checkout("أحمد");
        order.printInvoice();

        double total = shop.getProducts().stream()
            .filter(p -> p.getPrice() > 100)
            .mapToDouble(Product::getPrice)
            .sum();
        System.out.println("قيمة المنتجات >100: " + total);
    }
}

class Shop {
    private List<Product> products = new ArrayList<>();
    public void addProduct(Product p) { products.add(p); }
    public Product findProduct(String name) {
        return products.stream().filter(p -> p.getName().equals(name)).findFirst().orElse(null);
    }
    public List<Product> getProducts() { return products; }
}

class Product {
    private String name; private double price;
    public Product(String name, double price) { this.name=name; this.price=price; }
    public String getName() { return name; }
    public double getPrice() { return price; }
}

class Cart {
    private List<Product> items = new ArrayList<>();
    public void add(Product p) { if (p != null) items.add(p); }
    public Order checkout(String customer) {
        return new Order(customer, new ArrayList<>(items));
    }
}

class Order {
    private String customer; private List<Product> items;
    public Order(String customer, List<Product> items) {
        this.customer = customer; this.items = items;
    }
    public void printInvoice() {
        System.out.println("فاتورة — " + customer);
        items.forEach(p -> System.out.println("  " + p.getName() + ": " + p.getPrice()));
        double total = items.stream().mapToDouble(Product::getPrice).sum();
        System.out.println("الإجمالي: " + total + " ر.س");
    }
}""",
    },
}


def generate_mini_projects():
    rows = []
    for fn, proj in MINI_PROJECTS.items():
        body = f"""## الوصف

{proj['desc']}

## المفاهيم المطبّقة

- [[06 Encapsulation/01 - ما هو Encapsulation|Encapsulation]]
- [[07 Inheritance/01 - ما هو Inheritance|Inheritance]]
- [[13 Exception Handling/01 - try-catch-finally|Exception Handling]]
- [[14 Collections/01 - ArrayList|Collections]]

## الكود الكامل

```java
{proj['code']}
```

## تمارين إضافية

1. أضف validation للمدخلات.
2. اكتب unit tests للعمليات الأساسية.
3. وسّع النظام بميزة جديدة من اختيارك.

## روابط

- [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]]
- [[Relationships/00 - فهرس العلاقات|علاقات UML]]
"""
        w(f"18 Mini Projects/{fn}.md", f"---\ntags: [project, java]\n---\n\n# {proj['title']}\n\n{body}")
        rows.append(f"| [[18 Mini Projects/{fn}|{proj['title']}]] | {proj['desc'][:50]}... |")
    w("18 Mini Projects/00 - فهرس المشاريع.md", f"""---
tags: [projects, index]
---

# فهرس المشاريع المصغرة

| المشروع | الوصف |
|---------|-------|
{chr(10).join(rows)}

[[00 Dashboard/00 - الرئيسية|← الرئيسية]]
""")


# ═══════════════════════════════════════════════════════════════════════════════
# DESIGN PRINCIPLES
# ═══════════════════════════════════════════════════════════════════════════════

SOLID = {
    "S - Single Responsibility": ("مبدأ المسؤولية الواحدة SRP", "Single Responsibility Principle",
     "كل class مسؤول عن سبب واحد للتغيير.", """// سيء: class يجمع كل شيء
class Report { void generate(){} void saveToFile(){} void sendEmail(){} }

// جيد: فصل المسؤوليات
class ReportGenerator { String generate(){ return "..."; } }
class FileSaver { void save(String r){} }
class EmailSender { void send(String r){} }"""),
    "O - Open Closed": ("مبدأ مفتوح-مغلق OCP", "Open/Closed Principle",
     "مفتوح للتوسيع، مغلق للتعديل.", """interface Discount { double apply(double price); }
class StudentDiscount implements Discount {
    public double apply(double p) { return p * 0.9; }
}
class PriceCalculator {
    double calc(double price, Discount d) { return d.apply(price); }
}"""),
    "L - Liskov Substitution": ("مبدأ ليسكوف LSP", "Liskov Substitution Principle",
     "الابن يجب أن يُستبدل بالأب دون كسر السلوك.", """class Rectangle { protected int w, h;
    void setW(int w){this.w=w;} void setH(int h){this.h=h;}
    int area(){return w*h;}
}
// Square كـ Rectangle قد يكسر LSP إن غيّر السلوك"""),
    "I - Interface Segregation": ("مبدأ فصل الواجهات ISP", "Interface Segregation Principle",
     "واجهات صغيرة متخصصة أفضل من واجهة ضخمة.", """// سيء
interface Worker { void work(); void eat(); void sleep(); }
// جيد
interface Workable { void work(); }
interface Feedable { void eat(); }"""),
    "D - Dependency Inversion": ("مبدأ انعكاس التبعية DIP", "Dependency Inversion Principle",
     "اعتمد على abstractions لا concrete classes.", """interface MessageService { void send(String msg); }
class EmailService implements MessageService {
    public void send(String msg) { System.out.println("Email: " + msg); }
}
class Notification {
    private MessageService service;
    Notification(MessageService s) { service = s; }
    void notify(String m) { service.send(m); }
}"""),
}


def generate_design_principles():
    links = []
    for fn, (ar, en, desc, code) in SOLID.items():
        body = f"""## الشرح

{desc}

## في Java OOP

هذا المبدأ من [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]] الأساسية لبناء أنظمة قابلة للصيانة.

## مثال

```java
{code}
```

## أسئلة

1. كيف يُطبّق {en} في مشروعك الجامعي؟
2. ما علامة انتهاك هذا المبدأ في الكود؟

[[Design Principles/00 - فهرس المبادئ|← فهرس المبادئ]]
"""
        w(f"Design Principles/{fn}.md", f"# {ar}\n\n{body}")
        links.append(f"- [[Design Principles/{fn}|{ar}]]")

    for name, ar, desc, ex in [
        ("DRY", "Don't Repeat Yourself", "لا تكرر المنطق — استخرج methods مشتركة.",
         "void validateAge(int a){ if(a<0||a>120) throw new IllegalArgumentException(); }"),
        ("KISS", "Keep It Simple Stupid", "البساطة أفضل من التعقيد غير الضروري.",
         "// بدل 10 classes لحساب جمع بسيط — method واحدة كافية"),
    ]:
        w(f"Design Principles/{name}.md", f"# {name} — {ar}\n\n## الشرح\n\n{desc}\n\n```java\n{ex}\n```\n")
        links.append(f"- [[Design Principles/{name}|{name}]]")

    w("Design Principles/00 - فهرس المبادئ.md", "# فهرس مبادئ التصميم\n\n" + "\n".join(links))


# ═══════════════════════════════════════════════════════════════════════════════
# RELATIONSHIPS
# ═══════════════════════════════════════════════════════════════════════════════

RELATIONSHIPS = [
    ("Association", "الارتباط Association",
     "علاقة «يعرف» بين classين؛ الأكثر عمومية.",
     """┌─────────┐         ┌─────────┐
│ Student │────────>│ Course  │
└─────────┘  attends └─────────┘""",
     """class Student {
    private List<Course> courses; // يحضر مقررات
}"""),
    ("Aggregation", "التجميع Aggregation",
     "علاقة «جزء من» ضعيفة؛ الأجزاء قد تعيش بمفردها.",
     """┌──────────┐       ◇┌─────────┐
│Department│──────────│Professor│
└──────────┘          └─────────┘""",
     """class Department {
    private List<Professor> professors; // قد يعملون في أقسام أخرى
}"""),
    ("Composition", "التركيب Composition",
     "علاقة «جزء من» قوية؛ دورة حياة الجزء مرتبطة بالكل.",
     """┌──────┐     ◆┌──────┐
│ Car  │────────│Engine│
└──────┘        └──────┘""",
     """class Car {
    private final Engine engine = new Engine(); // يُنشأ مع السيارة
}"""),
    ("Dependency", "التبعية Dependency",
     "class يستخدم class آخر مؤقتًا (parameter, local).",
     """┌─────────┐ - - - -> ┌──────────┐
│ Service │            │ Repository│
└─────────┘            └──────────┘""",
     """class OrderService {
    void process(Order o, PaymentGateway gw) {
        gw.charge(o.getTotal());
    }
}"""),
    ("Inheritance", "الوراثة Inheritance",
     "is-a relationship؛ extends.",
     """┌─────────┐
│ Animal  │
└────┬────┘
     │ extends
┌────▼────┐
│   Dog   │
└─────────┘""",
     """class Dog extends Animal {
    @Override void speak() { System.out.println("نباح"); }
}"""),
]


def generate_relationships():
    links = []
    for fn, ar, desc, uml, code in RELATIONSHIPS:
        w(f"Relationships/{fn}.md", f"""# {ar}

## الشرح

{desc}

## UML

```
{uml}
```

## مثال Java

```java
{code}
```

راجع [[Comparisons/Composition vs Inheritance|Composition vs Inheritance]].

[[Relationships/00 - فهرس العلاقات|← فهرس العلاقات]]
""")
        links.append(f"- [[Relationships/{fn}|{ar}]]")
    w("Relationships/00 - فهرس العلاقات.md", "# فهرس العلاقات\n\n" + "\n".join(links))


# ═══════════════════════════════════════════════════════════════════════════════
# COMPARISONS
# ═══════════════════════════════════════════════════════════════════════════════

COMPARISONS = [
    ("Class vs Object", "Class مقابل Object",
     [("Class", "قالب/تعريف"), ("Object", "نسخة ملموسة")],
     "class Cookie {} → Cookie c = new Cookie();"),
    ("Interface vs Abstract Class", "Interface مقابل Abstract Class",
     [("Interface", "عقد، تعدد، default methods"), ("Abstract Class", "وراثة واحدة، حالة مشتركة")],
     "راجع [[10 Interfaces/01 - ما هي Interface|Interfaces]] و [[11 Abstract Classes/01 - ما هي Abstract Class|Abstract Classes]]"),
    ("Array vs ArrayList", "Array مقابل ArrayList",
     [("Array", "حجم ثابت، أسرع"), ("ArrayList", "ديناميكي، methods غنية")],
     "int[] a = new int[5]; vs ArrayList<Integer> list = new ArrayList<>();"),
    ("Overloading vs Overriding", "Overloading مقابل Overriding",
     [("Overloading", "نفس الاسم، معاملات مختلفة، compile-time"), ("Overriding", "نفس التوقيع، ابن يغيّر، runtime")],
     "راجع [[04 Methods/03 - Method Overloading|Overloading]] و [[07 Inheritance/03 - Method Overriding|Overriding]]"),
    ("Composition vs Inheritance", "Composition مقابل Inheritance",
     [("Composition", "has-a، مرن"), ("Inheritance", "is-a، قوي لكن محدود")],
     "فضّل composition عندما لا علاقة is-a حقيقية."),
    ("HashMap vs TreeMap", "HashMap مقابل TreeMap",
     [("HashMap", "O(1) متوسط، بلا ترتيب"), ("TreeMap", "O(log n)، مرتب حسب المفاتيح")],
     "HashMap للسرعة؛ TreeMap عند الحاجة للترتيب."),
]


def generate_comparisons():
    links = []
    for fn, title, rows, note in COMPARISONS:
        table = "| الجانب | الوصف |\n|--------|-------|\n" + "\n".join(f"| {a} | {b} |" for a, b in rows)
        w(f"Comparisons/{fn}.md", f"# {title}\n\n{table}\n\n## ملاحظة\n\n{note}\n")
        links.append(f"- [[Comparisons/{fn}|{title}]]")
    w("Comparisons/00 - فهرس المقارنات.md", "# فهرس المقارنات\n\n" + "\n".join(links))


# ═══════════════════════════════════════════════════════════════════════════════
# CHEAT SHEETS, FLASHCARDS, QUIZZES, GLOSSARY, INTERVIEW
# ═══════════════════════════════════════════════════════════════════════════════

CHAPTER_FOLDERS = {
    1: "01 Java Basics Review", 2: "02 Classes", 3: "03 Objects", 4: "04 Methods",
    5: "05 Constructors", 6: "06 Encapsulation", 7: "07 Inheritance", 8: "08 Polymorphism",
    9: "09 Abstraction", 10: "10 Interfaces", 11: "11 Abstract Classes", 12: "12 Packages",
    13: "13 Exception Handling", 14: "14 Collections", 15: "15 File Handling",
    16: "16 Generics", 17: "17 Lambda Expressions",
}

CHEAT_TOPICS = [
    (1, "Variables", "int, double, boolean, String, final, var"),
    (2, "Classes", "class, fields, static, main"),
    (4, "Methods", "signature, return, overloading, static"),
    (6, "Encapsulation", "private, getters, setters"),
    (7, "Inheritance", "extends, super, @Override"),
    (8, "Polymorphism", "upcasting, dynamic dispatch"),
    (10, "Interfaces", "implements, default methods"),
    (13, "Exceptions", "try-catch-finally, throws"),
    (14, "Collections", "ArrayList, HashMap, HashSet"),
    (16, "Generics", "<T>, wildcards"),
    (17, "Lambda", "() -> {}, functional interfaces, Stream"),
]


def generate_cheat_sheets():
    links = []
    for num, topic, points in CHEAT_TOPICS:
        folder = CHAPTER_FOLDERS[num]
        w(f"Cheat Sheets/ملخص الفصل {num:02d}.md", f"""# ملخص {topic}

## نقاط سريعة

{points}

## رابط الدرس

[[{folder}/00 - فهرس الفصل|الفصل {num:02d}]]

[[Cheat Sheets/00 - فهرس الملخصات|← الفهرس]]
""")
        links.append(f"- [[Cheat Sheets/ملخص الفصل {num:02d}|فصل {num:02d} — {topic}]]")
    w("Cheat Sheets/00 - فهرس الملخصات.md", "# فهرس الملخصات\n\n" + "\n".join(links))


def generate_flashcards():
    cards = []
    for ch in range(1, 18):
        folder = CHAPTER_FOLDERS[ch]
        cards.append((f"بطاقات الفصل {ch:02d}", [
            (f"ما موضوع الفصل {ch:02d}؟", f"راجع [[{folder}/00 - فهرس الفصل|فهرس الفصل {ch:02d}]]"),
            ("ما الفرق بين class و object؟", "Class قالب؛ Object نسخة."),
            ("ما Encapsulation؟", "إخفاء البيانات والوصول عبر methods."),
        ]))
    cards.append(("بطاقات عامة", [
        ("ما SOLID؟", "خمسة مبادئ تصميم OOP."),
        ("ما Polymorphism؟", "كائن واحد بأشكال متعددة."),
        ("متى نستخدم interface؟", "عند تعريف عقد دون تنفيذ."),
    ]))
    links = []
    for name, qa_list in cards:
        body = "\n\n".join(f"**س:** {q}\n\n**ج:** {a}" for q, a in qa_list)
        w(f"Flashcards/{name}.md", f"# {name}\n\n{body}\n")
        links.append(f"- [[Flashcards/{name}|{name}]]")
    w("Flashcards/00 - فهرس البطاقات.md", "# فهرس البطاقات\n\n" + "\n".join(links))


def generate_quizzes():
    links = []
    for ch in range(1, 18):
        fn = CHAPTER_FOLDERS[ch]
        body = f"""## أسئلة

1. اشرح المفهوم الرئيسي للفصل {ch:02d} بجملتين.
2. اكتب مثال Java يوضح فكرة من الفصل.
3. ما خطأ شائع في هذا الموضوع؟
4. كيف يرتبط هذا الفصل بالفصل التالي؟
5. (اختياري) سؤال تطبيقي من محاضرة الدكتور.

## الإجابات

<details>
<summary>اضغط لعرض الإجابات</summary>

1. راجع [[{fn}/00 - فهرس الفصل|فهرس الفصل]].
2. راجع أمثلة الدروس في نفس الفصل.
3. راجع قسم «الأخطاء الشائعة» في أي درس.
4. اتبع الترتيب الرقمي في [[00 Dashboard/00 - الرئيسية|اللوحة الرئيسية]].
5. يختلف حسب المنهج.

</details>

[[Quizzes/00 - فهرس الاختبارات|← الاختبارات]]
"""
        w(f"Quizzes/اختبار الفصل {ch:02d}.md", f"# اختبار الفصل {ch:02d}\n\n{body}")
        links.append(f"- [[Quizzes/اختبار الفصل {ch:02d}|اختبار الفصل {ch:02d}]]")
    w("Quizzes/00 - فهرس الاختبارات.md", "# فهرس الاختبارات\n\n" + "\n".join(links))


GLOSSARY_TERMS = [
    ("Class", "قالب يصف خصائص وسلوك الكائنات."),
    ("Object", "نسخة ملموسة من class."),
    ("Encapsulation", "إخفاء التفاصيل الداخلية والوصول المضبوط."),
    ("Inheritance", "وراثة خصائص class آخر عبر extends."),
    ("Polymorphism", "قدرة كائن على أخذ أشكال متعددة."),
    ("Abstraction", "إظهار الأساس وإخفاء التعقيد."),
    ("Interface", "عقد methods دون تنفيذ إلزامي."),
    ("Abstract Class", "class لا يُنشأ منه object وقد يحتوي abstract methods."),
    ("Constructor", "method خاص لتهيئة الكائن عند new."),
    ("Method", "دالة داخل class تصف سلوكًا."),
    ("Field", "متغير حالة داخل class."),
    ("static", "ينتمي للـ class وليس لنسخة."),
    ("this", "مرجع للكائن الحالي."),
    ("super", "مرجع للـ superclass."),
    ("Override", "إعادة تعريف method موروث بنفس التوقيع."),
    ("Overload", "نفس اسم method بمعاملات مختلفة."),
    ("Package", "حزمة لتنظيم classes."),
    ("import", "استيراد class من package."),
    ("Exception", "حدث استثنائي يقطع التدفق الطبيعي."),
    ("try-catch", "معالجة exceptions."),
    ("finally", "كتلة تُنفّذ دائمًا."),
    ("ArrayList", "قائمة ديناميكية."),
    ("HashMap", "خريطة key-value."),
    ("HashSet", "مجموعة عناصر فريدة."),
    ("Iterator", "مُكرّر للمجموعات."),
    ("Generics", "معاملات نوع لـ type safety."),
    ("Lambda", "تعبير دالة مختصر."),
    ("Functional Interface", "واجهة بـ abstract method واحد."),
    ("Stream", "تدفق بيانات للمعالجة الدالية."),
    ("JVM", "Java Virtual Machine."),
    ("JDK", "Java Development Kit."),
    ("JRE", "Java Runtime Environment."),
    ("Primitive Type", "نوع أساسي: int, double, ..."),
    ("Reference Type", "نوع يشير لكائن."),
    ("null", "عدم الإشارة لأي object."),
    ("final", "منع إعادة التعيين."),
    ("private", "وصول داخل class فقط."),
    ("public", "وصول من أي مكان."),
    ("protected", "وصول في الحزمة والورثة."),
    ("Getter", "method للقراءة."),
    ("Setter", "method للكتابة مع تحكم."),
    ("Upcasting", "مرجع أب يشير لكائن ابن."),
    ("Downcasting", "تحويل مرجع أب إلى ابن."),
    ("Composition", "has-a بعلاقة قوية."),
    ("Aggregation", "has-a بعلاقة ضعيفة."),
    ("Association", "علاقة معرفة بين classين."),
    ("Dependency", "استخدام مؤقت لـ class."),
    ("SOLID", "خمسة مبادئ تصميم."),
    ("DRY", "Don't Repeat Yourself."),
    ("KISS", "Keep It Simple."),
    ("OOP", "Object-Oriented Programming."),
    ("API", "واجهة برمجة التطبيقات."),
    ("JDK Collection", "إطار List, Set, Map."),
    ("Autoboxing", "تحويل primitive إلى wrapper تلقائيًا."),
    ("Immutable", "كائن لا يتغير بعد الإنشاء."),
    ("Singleton", "نمط تصميم: نسخة واحدة."),
    ("Factory", "نمط إنشاء objects."),
]


def generate_glossary():
    rows = "\n".join(f"| **{term}** | {defn} | [[Glossary/00 - المعجم#^{term.replace(' ', '-').lower()}|↗]] |"
                     for term, defn in GLOSSARY_TERMS)
    anchors = "\n".join(f"### {term}\n\n{defn}\n" for term, defn in GLOSSARY_TERMS)
    w("Glossary/00 - المعجم.md", f"""# معجم مصطلحات Java OOP

> {len(GLOSSARY_TERMS)}+ مصطلح

## جدول سريع

| المصطلح | التعريف | |
|---------|---------|---|
{rows}

---

## تفاصيل

{anchors}

[[00 Dashboard/00 - الرئيسية|← الرئيسية]]
""")


INTERVIEW_QUESTIONS = [
    ("أساسيات", [
        "ما الفرق بين == و equals()؟",
        "اشرح JVM, JRE, JDK.",
        "ما الفرق بين String و StringBuilder؟",
    ]),
    ("OOP", [
        "ما أركان OOP الأربعة؟",
        "متى تستخدم abstract class ومتى interface؟",
        "اشرح Polymorphism بمثال.",
    ]),
    ("متقدم", [
        "ما الفرق بين HashMap و ConcurrentHashMap؟",
        "اشرح try-with-resources.",
        "ما الفرق بين fail-fast و fail-safe iterators؟",
    ]),
    ("تصميم", [
        "اشرح SOLID باختصار.",
        "Composition vs Inheritance — متى أختار؟",
        "ما Design Patterns تعرفها؟",
    ]),
]


def generate_interview():
    sections = []
    for section, questions in INTERVIEW_QUESTIONS:
        qs = "\n".join(f"{i+1}. {q}\n   - *نصيحة:* راجع الدروس ذات الصلة في الحقيبة." for i, q in enumerate(questions))
        sections.append(f"## {section}\n\n{qs}")
    w("Interview Questions/00 - فهرس الأسئلة.md", "# أسئلة المقابلات\n\n" + "\n\n".join(sections) +
      "\n\n---\n\n[[Glossary/00 - المعجم|المعجم]] • [[Cheat Sheets/00 - فهرس الملخصات|ملخصات]]")


# ═══════════════════════════════════════════════════════════════════════════════
# DASHBOARD + MAIN
# ═══════════════════════════════════════════════════════════════════════════════

def generate_dashboard():
    dash = r"""---
tags: [dashboard, index]
aliases: [Home, الرئيسية]
---

# Object-Oriented Programming using Java
## حقيبة دراسية شاملة — من الصفر إلى الاحتراف الجامعي

> مرحبًا بك في مركز التحكم بحقيبة **Java OOP**.

---

## خريطة المسار الدراسي

```
الأساسيات ──► البنية ──► المبادئ ──► المتقدم ──► المشاريع
   │              │           │            │            │
 Ch 01-03      Ch 04-06    Ch 07-11    Ch 12-17     Ch 18
```

---

## الفصول الدراسية

| # | الفصل | المحتوى |
|---|-------|---------|
| 01 | [[01 Java Basics Review/00 - فهرس الفصل\|Java Basics]] | المتغيرات، الأنواع، التحكم |
| 02 | [[02 Classes/00 - فهرس الفصل\|Classes]] | تعريف Class، Fields، static |
| 03 | [[03 Objects/00 - فهرس الفصل\|Objects]] | إنشاء Objects، References |
| 04 | [[04 Methods/00 - فهرس الفصل\|Methods]] | الدوال، Overloading |
| 05 | [[05 Constructors/00 - فهرس الفصل\|Constructors]] | البنّاءات، this |
| 06 | [[06 Encapsulation/00 - فهرس الفصل\|Encapsulation]] | private، getters/setters |
| 07 | [[07 Inheritance/00 - فهرس الفصل\|Inheritance]] | extends، super |
| 08 | [[08 Polymorphism/00 - فهرس الفصل\|Polymorphism]] | Upcasting، overriding |
| 09 | [[09 Abstraction/00 - فهرس الفصل\|Abstraction]] | إخفاء التفاصيل |
| 10 | [[10 Interfaces/00 - فهرس الفصل\|Interfaces]] | implements، default |
| 11 | [[11 Abstract Classes/00 - فهرس الفصل\|Abstract Classes]] | abstract methods |
| 12 | [[12 Packages/00 - فهرس الفصل\|Packages]] | import، modularity |
| 13 | [[13 Exception Handling/00 - فهرس الفصل\|Exceptions]] | try-catch-finally |
| 14 | [[14 Collections/00 - فهرس الفصل\|Collections]] | List، Map، Set |
| 15 | [[15 File Handling/00 - فهرس الفصل\|File I/O]] | BufferedReader |
| 16 | [[16 Generics/00 - فهرس الفصل\|Generics]] | Type safety |
| 17 | [[17 Lambda Expressions/00 - فهرس الفصل\|Lambda]] | Functional interfaces |
| 18 | [[18 Mini Projects/00 - فهرس المشاريع\|Mini Projects]] | 8 مشاريع كاملة |

---

## موارد إضافية

- [[Cheat Sheets/00 - فهرس الملخصات\|Cheat Sheets]]
- [[Flashcards/00 - فهرس البطاقات\|Flashcards]]
- [[Quizzes/00 - فهرس الاختبارات\|Quizzes]]
- [[Comparisons/00 - فهرس المقارنات\|Comparisons]]
- [[Relationships/00 - فهرس العلاقات\|Relationships]]
- [[Design Principles/00 - فهرس المبادئ\|Design Principles]]
- [[Glossary/00 - المعجم\|Glossary]]
- [[Interview Questions/00 - فهرس الأسئلة\|Interview Questions]]

#java #oop #dashboard
"""
    w("00 Dashboard/00 - الرئيسية.md", dash)


def main():
    global FILE_COUNT
    FILE_COUNT = 0
    print("Generating Java OOP Obsidian vault...")
    generate_dashboard()
    for ch in CHAPTERS:
        generate_chapter_from_data(ch)
    generate_compact_chapters()
    generate_mini_projects()
    generate_design_principles()
    generate_relationships()
    generate_comparisons()
    generate_cheat_sheets()
    generate_flashcards()
    generate_quizzes()
    generate_glossary()
    generate_interview()
    print(f"Done! Generated {FILE_COUNT} markdown files in {VAULT}")


if __name__ == "__main__":
    main()
