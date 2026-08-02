---
tags: [chapter-02, lesson, java, oop]
aliases: [المتغيرات والدوال static]
---

# المتغيرات والدوال static

> الفصل: [[02 Classes/00 - فهرس الفصل|02 Classes]]

---

## شرح مبسط

كلمة **`static`** تعني أن العضو ينتمي للـ **Class** نفسه وليس لنسخة معينة.

---

## الفكرة

الـ static fields تُشارك بين كل objects. الـ static methods تُستدعى بـ `ClassName.method()` دون `new`.

---

## المشكلة التي يحلها

ثوابت مشتركة (MAX_SIZE)، دوال مساعدة (Math.abs)، عدادات للكائنات المُنشأة.

---

## الأخطاء الشائعة

1. الوصول لـ instance field من static method مباشرة.
2. استخدام `this` في static context.
3. جعل كل شيء static «للتبسيط».
4. static mutable state يسبب bugs في التزامن.
5. استدعاء non-static method من static دون object.

---

## أفضل الممارسات

- static للثوابت والutility methods.
- تجنب static mutable globals.
- لا تُفرط في static — يصعّب الاختبار.
- `main` يجب أن تكون static.

---

## أمثلة كثيرة

```java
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
```

---

## رسومات ASCII

```
Class Counter
┌─────────────────┐
│ static total=2  │◄── مشترك
└────────┬────────┘
         │
    ┌────┴────┐
    ▼         ▼
  obj1      obj2
  id=1      id=2
```

---

## UML بسيط

```
<<static>>
Counter
+ totalObjects: int $
+ getTotal(): int $
─────────────
- id: int
```

---

## مقارنات

| static | non-static |
|--------|------------|
| ينتمي للـ class | ينتمي للـ object |
| مرة واحدة في الذاكرة | لكل object نسخة |
| لا يستخدم this | يستخدم this |

---

## أسئلة

1. لماذا main static؟
2. هل يمكن override static method؟
3. ما static block؟

---

## تمارين

1. أنشئ class بـ static constant PI.
2. عدّ الكائنات المُنشأة بـ static counter.
3. اشرح لماذا لا يمكن `this` في static method.

---

## حلول

```java
public class MathUtil {
    public static final double PI = 3.14159;
    public static double circleArea(double r) {
        return PI * r * r;
    }
}
```

---

← [[02 Classes/02 - الحقول Fields|السابق]]  

#java #oop #chapter-02
