---
tags: [chapter-01, lesson, java, oop]
aliases: [التحكم في التدفق Control Flow]
---

# التحكم في التدفق Control Flow

> الفصل: [[01 Java Basics Review/00 - فهرس الفصل|01 Java Basics Review]]

---

## شرح مبسط

التحكم في التدفق يوجّه تنفيذ البرنامج: **if-else**، **switch**، **for**، **while**، **do-while**، و **break/continue**.

---

## الفكرة

بدون هياكل تحكم، البرنامج ينفّذ خطًا بخط دون قرارات أو تكرار. هذه الهياكل أساس الخوارزميات.

---

## المشكلة التي يحلها

اتخاذ قرارات (هل الطالب ناجح؟) وتكرار عمليات (معالجة كل عنصر في قائمة).

---

## الأخطاء الشائعة

1. استخدام `=` بدل `==` في if.
2. نسيان `break` في switch (fall-through غير مقصود).
3. حلقات لا نهائية بسبب عدم تحديث متغير الشرط.
4. switch على String دون التعامل مع null.
5. تداخل if عميق (arrow of doom).

---

## أفضل الممارسات

- فضّل switch expression (Java 14+) عندما يناسب.
- استخدم enhanced for للتكرار على collections.
- اجعل شروط if بسيطة؛ استخرج methods.
- تجنب `break` في الحلقات إلا للضرورة.

---

## أمثلة كثيرة

```java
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
```

---

## رسومات ASCII

```
       ┌─── if (cond) ───┐
       │                   │
    true                 false
       │                   │
    block A            block B
       └─────────┬─────────┘
                 ▼
              continue
```

---

## UML بسيط

```
[ControlFlow] ──contains──> [if]
              ──contains──> [for]
              ──contains──> [while]
```

---

## مقارنات

| الهيكل | الاستخدام |
|--------|-----------|
| if-else | قرارات متفرعة |
| switch | قيم محددة متعددة |
| for | تكرار بعدد معروف |
| while | تكرار بشرط |

---

## أسئلة

1. ما fall-through في switch؟
2. الفرق بين while و do-while؟
3. متى تستخدم continue؟
4. ما switch expression؟

---

## تمارين

1. اطبع جدول ضرب لرقم 7.
2. اكتب برنامجًا يجد أكبر رقم في مصفوفة.
3. استخدم switch لتحويل رقم شهر إلى اسم.

---

## حلول

```java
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
```

---

← [[01 Java Basics Review/03 - المعاملات Operators|السابق]]  

#java #oop #chapter-01
