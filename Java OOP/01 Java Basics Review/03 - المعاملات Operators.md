---
tags: [chapter-01, lesson, java, oop]
aliases: [المعاملات Operators]
---

# المعاملات Operators

> الفصل: [[01 Java Basics Review/00 - فهرس الفصل|01 Java Basics Review]]

---

## شرح مبسط

المعاملات **Operators** رموز تنفّذ عمليات على operands: حسابية، منطقية، مقارنة، وإسناد.

---

## الفكرة

تُصنّف إلى: Arithmetic (`+`,`-`,`*`,`/`,`%`)، Relational (`==`,`!=`,`<`,`>`)، Logical (`&&`,`||`,`!`)، Assignment (`=`,`+=`)، و Unary (`++`,`--`).

---

## المشكلة التي يحلها

تبسيط التعبيرات الحسابية والمنطقية دون كتابة methods طويلة لكل عملية.

---

## الأخطاء الشائعة

1. استخدام `/` بين intين يعطي قسمة صحيحة.
2. `a = b = c = 5` يسبب ارتباكًا في القراءة.
3. `&&` و `||` لا يقيّمان الطرف الثاني دائمًا (short-circuit).
4. الخلط بين `&` و `&&`.
5. تجاهل أولوية المعاملات (operator precedence).

---

## أفضل الممارسات

- استخدم أقواسًا `()` لتوضيح النية.
- استخدم `Math` للدوال المتقدمة.
- افهم short-circuit في الشروط المركبة.
- لا تُعقّد التعبيرات في سطر واحد.

---

## أمثلة كثيرة

```java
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
```

---

## رسومات ASCII

```
  a + b * c
      │   │   │
      │   └───┴── * أولاً
      └────────── + ثانيًا

  short-circuit:
  false && ???  → لا يُقيّم ???
  true  || ???  → لا يُقيّم ???
```

---

## UML بسيط

```
Operators ──uses──> Operands
   │
   ├── Arithmetic
   ├── Relational
   └── Logical
```

---

## مقارنات

| المعامل | المعنى | ملاحظة |
|---------|--------|--------|
| `==` | يساوي | للـ primitives |
| `.equals()` | يساوي | للـ Objects |
| `%` | باقي القسمة | مفيد للزوجية |
| `?:` | ternary | شرط مختصر |

---

## أسئلة

1. ما ناتج `7 / 2` و `7.0 / 2`؟
2. اشرح short-circuit evaluation.
3. ما الفرق بين `i++` و `++i`؟
4. متى تستخدم ternary operator؟

---

## تمارين

1. اكتب تعبيرًا يحدد إذا كان العدد زوجيًا أم فرديًا.
2. احسب قيمة `x` بعد: `int x = 5; x *= 2 + 3;`
3. استخدم ternary لاختيار الأكبر بين رقمين.

---

## حلول

```java
public class EvenOdd {
    public static void main(String[] args) {
        int n = 7;
        String result = (n % 2 == 0) ? "زوجي" : "فردي";
        System.out.println(n + " " + result);
    }
}
```

---

← [[01 Java Basics Review/02 - أنواع البيانات Data Types|السابق]]    [[01 Java Basics Review/04 - التحكم Control Flow|التالي]] →

#java #oop #chapter-01
