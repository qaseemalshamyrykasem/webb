---
tags: [chapter-14, lesson, java, oop]
aliases: [HashSet و Iterator]
---

# HashSet و Iterator

> الفصل: [[14 Collections/00 - فهرس الفصل|14 Collections]]

---

## شرح مبسط

في هذا الدرس نتعمّق في **HashSet/Iterator** (HashSet و Iterator). Set: عناصر فريدة.

---

## الفكرة

**HashSet/Iterator** هو مفهوم محوري في البرمجة كائنية التوجه. - Set: عناصر فريدة.
- Iterator للتكرار الآمن.

---

## المشكلة التي يحلها

بدون فهم HashSet/Iterator، يصعب بناء أنظمة قابلة للصيانة. يحل مشكلة تنظيم الكود وإعادة الاستخدام.

---

## الأخطاء الشائعة

1. تجاهل الفرق بين compile-time و runtime في سياق HashSet/Iterator.
2. خلط المصطلحات العربية مع الإنجليزية دون فهم دقيق لـ HashSet/Iterator.
3. نسخ كود من الإنترنت دون فهم تدفق التنفيذ.
4. عدم اختبار الحالات الحدية (edge cases).
5. إهمال رسائل الخطأ والـ exceptions.

---

## أفضل الممارسات

- اقرأ توثيق Oracle/Java عن HashSet/Iterator.
- اكتب أمثلة صغيرة وجرّبها في IDE.
- ارسم UML أو ASCII قبل كتابة الكود.
- اربط المفهوم بمشروع مصغر من [[18 Mini Projects/00 - فهرس المشاريع|المشاريع]].
- راجع [[Glossary/00 - المعجم|المعجم]] للمصطلحات.

---

## أمثلة كثيرة

### الكود الأساسي

```java
import java.util.*;
HashSet<Integer> set = new HashSet<>();
set.add(1); set.add(1); // واحد فقط
Iterator<Integer> it = set.iterator();
while (it.hasNext()) System.out.println(it.next());
```

---

## رسومات ASCII

```
  [HashSet/Iterator]
       │
       ▼
  Java OOP Core
```

---

## UML بسيط

```
┌─────────────┐
│ HashSet/Iter│
└─────────────┘
```

---

## مقارنات

| الجانب | التفاصيل |
|--------|----------|
| المفهوم | HashSet/Iterator |
| الأهمية | أساسي في Java OOP |

---

## أسئلة

1. عرّف HashSet/Iterator بلغتك الخاصة.
2. متى تستخدم HashSet/Iterator في مشروع حقيقي؟
3. ما العلاقة بين HashSet/Iterator و OOP؟
4. اذكر خطأ شائعًا وكيف تتجنبه.

---

## تمارين

1. طبّق HashSet/Iterator في class بسيط من عالمك الدراسي.
2. عدّل المثال لإضافة validation.
3. اكتب اختبارًا يدويًا يغطي حالتين: نجاح وفشل.

---

## حلول

```java
// حل مبسط — راجع الكود أعلاه وعدّله
import java.util.*;
```


#java #oop #chapter-14
