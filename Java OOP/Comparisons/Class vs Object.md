# Class مقابل Object

> [[Comparisons/00 - فهرس المقارنات|فهرس المقارنات]]

---

## الجدول الرئيسي

| الجانب | Class | Object |
|--------|-------|--------|
| **التعريف** | قالب (Blueprint) يصف الخصائص والسلوك | نسخة ملموسة (Instance) من الـ Class |
| **الوجود** | منطقي — يوجد في الكود | مادي — يُنشأ في الذاكرة (Heap) |
| **العدد** | واحد لكل نوع | متعدد — يمكن إنشاء آلاف Objects |
| **الكلمة المفتاحية** | `class` | `new` |
| **المثال** | `class Car { }` | `Car myCar = new Car();` |
| **الذاكرة** | Method Area (بيانات الـ Class) | Heap (بيانات كل Object) |
| **التغيير** | تعديل Class يؤثر على Objects المستقبلية | كل Object مستقل |

---

## تشبيه من الواقع

```
Class = مخطط البيت 🏗️
Object = بيت مبني فعلياً 🏠

مخطط واحد → يمكن بناء عشرات البيوت
كل بيت مستقل (لون مختلف، سكان مختلفون)
```

---

## مثال Java

```java
// ─── Class: القالب ───
public class Student {
    String name;   // Field — لكل Object نسخة خاصة
    int age;

    void study() {
        System.out.println(name + " يدرس");
    }
}

public class ClassVsObject {
    public static void main(String[] args) {
        // ─── Objects: نسخ ملموسة ───
        Student s1 = new Student();  // Object 1
        s1.name = "أحمد";
        s1.age = 20;

        Student s2 = new Student();  // Object 2 — مستقل تماماً
        s2.name = "فاطمة";
        s2.age = 22;

        s1.study();  // أحمد يدرس
        s2.study();  // فاطمة تدرس
        // s1 و s2 كائنان مختلفان في الذاكرة
    }
}
```

---

## رسم ASCII

```
     Class: Student                Objects في Heap
    ┌──────────────┐         ┌─────────┐  ┌─────────┐
    │ name: String │ ──new──►│ أحمد,20 │  │ فاطمة,22│
    │ age: int     │ ──new──►└─────────┘  └─────────┘
    │ study()      │              s1           s2
    └──────────────┘
      (قالب واحد)            (نسختان مستقلتان)
```

---

## أسئلة سريعة

1. هل يمكن وجود Object بدون Class؟ (لا في Java التقليدية)
2. هل تغيير Field في s1 يؤثر على s2؟ (لا)
3. ما الفرق بين `Student s;` و `Student s = new Student();`؟

---

راجع: [[02 Classes/01 - تعريف Class|تعريف Class]] | [[03 Objects/01 - إنشاء Objects|إنشاء Objects]] | [[Glossary/00 - المعجم|المعجم]]
