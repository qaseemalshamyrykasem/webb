---
tags: [chapter-01, lesson, java, oop]
aliases: [أنواع البيانات Data Types]
---

# أنواع البيانات Data Types

> الفصل: [[01 Java Basics Review/00 - فهرس الفصل|01 Java Basics Review]]

---

## شرح مبسط

Java تقسم الأنواع إلى **Primitive Types** (8 أنواع أساسية) و **Reference Types** (Objects, Arrays, Interfaces).

---

## الفكرة

كل نوع يحدد نطاق القيم والعمليات. الـ Primitives تُخزّن القيمة مباشرة؛ الـ References تخزّن عنوان الكائن في الـ Heap.

---

## المشكلة التي يحلها

اختيار النوع الصحيح يمنع overflow، يوفر ذاكرة، ويجعل الكود آمنًا نوعيًا (type-safe).

---

## الأخطاء الشائعة

1. استخدام `byte` دون حاجة حقيقية.
2. مقارنة Strings بـ `==` بدل `.equals()`.
3. تجاهل Unicode في `char`.
4. عدم معرفة نطاق `int` (-2^31 إلى 2^31-1).
5. الخلط بين widening و narrowing conversion.

---

## أفضل الممارسات

- استخدم `int` افتراضيًا للأعداد الصحيحة.
- استخدم `long` مع اللاحقة `L` للأعداد الكبيرة.
- استخدم `BigDecimal` للمال بدقة.
- افهم **Autoboxing** و **Unboxing**.
- راجع [[Comparisons/Primitive vs Reference|Primitive vs Reference]].

---

## أمثلة كثيرة

```java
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
```

---

## رسومات ASCII

```
Primitive Types (8)
byte ─ short ─ int ─ long
      float ─ double
      char, boolean

Reference → Heap (Objects)
```

---

## UML بسيط

```
<<primitive>>
byte
short
int
long
float
double
char
boolean
```

---

## مقارنات

| النوع | الحجم | مثال استخدام |
|-------|-------|--------------|
| int | 4 bytes | العدادات |
| double | 8 bytes | الحسابات العلمية |
| boolean | 1 bit | الشروط |
| String | variable | النصوص |

---

## أسئلة

1. اذكر الـ 8 primitive types.
2. ما Autoboxing؟
3. لماذا `3.14` يُعتبر double افتراضيًا؟
4. ما الفرق بين `null` و `0`؟

---

## تمارين

1. اكتب برنامجًا يحوّل درجة حرارة من Celsius إلى Fahrenheit.
2. جرّب overflow على `byte` بجمع 127 + 1.
3. قارن `"Java"` بـ `new String("Java")` باستخدام `==` و `.equals()`.

---

## حلول

```java
public class TempConvert {
    public static void main(String[] args) {
        double celsius = 25.0;
        double fahrenheit = (celsius * 9/5.0) + 32;
        System.out.println(celsius + "°C = " + fahrenheit + "°F");
    }
}
```

---

← [[01 Java Basics Review/01 - المتغيرات Variables|السابق]]    [[01 Java Basics Review/03 - المعاملات Operators|التالي]] →

#java #oop #chapter-01
