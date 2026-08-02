---
tags: [chapter-02, lesson, java, oop]
aliases: [تعريف الـ Class]
---

# تعريف الـ Class

> الفصل: [[02 Classes/00 - فهرس الفصل|02 Classes]]

---

## شرح مبسط

الـ **Class** هو قالب (blueprint) يصف خصائص وسلوك الكائنات من نفس النوع.

---

## الفكرة

يجمع **Fields** (البيانات) و **Methods** (السلوك) في وحدة واحدة. كل ملف `.java` عام يحتوي class عام واحد بنفس الاسم.

---

## المشكلة التي يحلها

تنظيم الكود حول كيانات العالم الحقيقي (Student, BankAccount) بدل دوال متفرقة.

---

## الأخطاء الشائعة

1. نسيان كلمة `public` للـ class الرئيسي.
2. اسم الملف لا يطابق اسم الـ class.
3. خلط instance fields مع local variables.
4. جعل كل شيء public.
5. class فارغ بلا fields أو methods.

---

## أفضل الممارسات

- class واحد public لكل ملف.
- ابدأ بحقول ثم constructors ثم methods.
- استخدم تعليق JavaDoc للـ APIs العامة.
- راجع [[06 Encapsulation/01 - ما هو Encapsulation|Encapsulation]] لاحقًا.

---

## أمثلة كثيرة

```java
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
```

---

## رسومات ASCII

```
  Class Student (Blueprint)
  ┌─────────────────────┐
  │ name: String        │
  │ studentId: int      │
  │ gpa: double         │
  ├─────────────────────┤
  │ displayInfo()       │
  └─────────────────────┘
         │
         ▼  new Student()
  Object في الذاكرة
```

---

## UML بسيط

```
┌──────────────┐
│   Student    │
├──────────────┤
│ - name       │
│ - studentId  │
│ - gpa        │
├──────────────┤
│ + displayInfo│
└──────────────┘
```

---

## مقارنات

| المفهوم | الوصف |
|---------|-------|
| Class | التعريف/القالب |
| Object | نسخة ملموسة |
| Field | متغير داخل class |
| Method | دالة داخل class |

---

## أسئلة

1. ما الفرق بين class و object؟
2. لماذا يجب تطابق اسم الملف مع class؟
3. ما default access modifier للـ fields؟

---

## تمارين

1. أنشئ class `Book` بحقول title, author, price.
2. أضف method لطباعة تفاصيل الكتاب.
3. أنشئ كائنين مختلفين من نفس class.

---

## حلول

```java
public class Book {
    String title;
    String author;
    double price;

    void printDetails() {
        System.out.println(title + " — " + author + " (" + price + " ر.س)");
    }
}
```

---

  [[02 Classes/02 - الحقول Fields|التالي]] →

#java #oop #chapter-02
