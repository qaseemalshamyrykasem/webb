---
tags: [chapter-15, lesson, java, oop]
aliases: [BufferedReader]
---

# BufferedReader

> الفصل: [[15 File Handling/00 - فهرس الفصل|15 File Handling]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **BufferedReader** (BufferedReader). قراءة فعّالة سطرًا بسطر.

---

## الفكرة

**BufferedReader** هو مفهوم محوري في البرمجة كائنية التوجه. - قراءة فعّالة سطرًا بسطر.
- مع try-with-resources.

---

## المشكلة التي يحلها

بدون فهم BufferedReader، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق BufferedReader.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ BufferedReader.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن BufferedReader.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
import java.io.*;
try (BufferedReader br = new BufferedReader(new FileReader("in.txt"))) {
    String line;
    while ((line = br.readLine()) != null) {
        System.out.println(line);
    }
} catch (IOException e) { e.printStackTrace(); }
```

---

## رسومات ASCII

```
  [BufferedReader]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ BufferedRead│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | BufferedReader |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف BufferedReader بلغتك الخاصة.
2. متى تستخدم BufferedReader في مشروع حقيقي؟
3. ما العلاقة بين BufferedReader و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق BufferedReader في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
import java.io.*;
```


#java #oop #chapter-15
