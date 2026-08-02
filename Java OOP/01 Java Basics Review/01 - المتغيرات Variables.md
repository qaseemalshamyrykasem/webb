---
tags: [chapter-01, lesson, java, oop]
aliases: [المتغيرات Variables في Java]
---

# المتغيرات Variables في Java

> الفصل: [[01 Java Basics Review/00 - فهرس الفصل|01 Java Basics Review]]

---

## شرح مبسط

المتغير **Variable** هو مكان مسمّى في الذاكرة يخزّن قيمة يمكن تغييرها أثناء تشغيل البرنامج. في Java يجب تحديد **Data Type** قبل الاستخدام.

---

## الفكرة

كل متغير له **اسم** (identifier) و**نوع** (type) و**قيمة** (value). الاسم يشير إلى موقع في الذاكرة؛ النوع يحدد حجم التخزين والعمليات المسموحة.

---

## المشكلة التي يحلها

بدون متغيرات، لا يمكن للبرنامج تذكر البيانات بين الأسطر. المتغيرات تسمح بتخزين أرقام الطلاب، الأسماء، الحالات، والنتائج الحسابية.

---

## الأخطاء الشائعة

1. استخدام متغير دون تهيئة (initialization) في السياقات التي تتطلب قيمة مبدئية.
2. اختيار `float` بدل `double` للدقة العالية.
3. تسمية متغيرات بأسماء غير واضحة مثل `x`, `temp`.
4. إعادة تعريف متغير بنفس الاسم في نفس النطاق (scope).
5. استخدام `var` دون فهم النوع المستنتج.

---

## أفضل الممارسات

- استخدم أسماء وصفية: `studentCount` بدل `n`.
- اختر النوع الأنسب: `int` للأعداد الصحيحة، `double` للكسور.
- عيّن قيمة ابتدائية عند الإعلان إن أمكن.
- التزم بـ **camelCase** لأسماء المتغيرات.
- استخدم `final` للثوابت التي لا تتغير.

---

## أمثلة كثيرة

### مثال 1: إعلان وتهيئة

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
```

---

## رسومات ASCII

```
  الذاكرة (Stack)
  ┌─────────────┬─────────┐
  │   age       │   20    │
  ├─────────────┼─────────┤
  │   gpa       │  3.75   │
  ├─────────────┼─────────┤
  │ isEnrolled  │  true   │
  └─────────────┴─────────┘
```

---

## UML بسيط

```
┌──────────────────┐
│  VariablesDemo   │
├──────────────────┤
│ - age: int       │
│ - gpa: double    │
│ - name: String   │
├──────────────────┤
│ + main()         │
└──────────────────┘
```

---

## مقارنات

| المفهوم | الوصف |
|---------|-------|
| Primitive | قيم مباشرة: int, double, boolean... |
| Reference | مرجع لكائن: String, arrays, objects |
| final | مرجع/قيمة لا تُعاد تعيينها |
| var | استنتاج النوع من القيمة |

---

## أسئلة

1. ما الفرق بين `int` و `Integer`؟
2. لماذا لا يمكن استخدام `var` كحقل class؟
3. ما معنى `final` مع متغير reference؟
4. اشرح مفهوم scope للمتغير المحلي.

---

## تمارين

1. أنشئ برنامجًا يحسب مساحة مستطيل (الطول والعرض متغيران).
2. عرّف ثوابت لأسماء أيام الأسبوع واطبع يومًا عشوائيًا.
3. استخدم `var` في ثلاثة إعلانات مختلفة واذكر الأنواع المستنتجة.

---

## حلول

```java
// تمرين 1
public class RectangleArea {
    public static void main(String[] args) {
        double length = 5.0;
        double width = 3.0;
        double area = length * width;
        System.out.println("المساحة: " + area);
    }
}
```

---

  [[01 Java Basics Review/02 - أنواع البيانات Data Types|التالي]] →

#java #oop #chapter-01
