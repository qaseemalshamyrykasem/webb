---
tags: [chapter-06, lesson, java, oop, encapsulation]
aliases: [ما هو Encapsulation, التغليف]
---

# ما هو Encapsulation؟

> الفصل: [[06 Encapsulation/00 - فهرس الفصل|06 Encapsulation]] | التالي: [[06 Encapsulation/02 - Getters و Setters|Getters و Setters]]

---

## شرح مبسط

**Encapsulation** (التغليف) هو أحد الركائز الأربع للـ OOP. يعني **إخفاء البيانات الداخلية** (Data Hiding) داخل الـ Class، والسماح بالوصول إليها فقط عبر **واجهة محكومة** (Controlled Interface) مثل الـ Getters والـ Setters.

تخيّل خزنة بنك: لا يمكنك الوصول للنقود مباشرة، بل تتعامل مع موظف عبر نافذة محددة (إيداع، سحب، استعلام).

---

## الفكرة

### ما هو؟
ربط البيانات (Fields) بالدوال (Methods) التي تعمل عليها داخل وحدة واحدة (Class)، مع **تقييد الوصول المباشر** للبيانات عبر معدّلات الوصول (Access Modifiers).

### لماذا؟
1. **حماية البيانات** من التعديل العشوائي.
2. **التحكم في القيم** — يمكن رفض قيم غير منطقية (مثل GPA سالب).
3. **مرونة التغيير** — يمكن تغيير التنفيذ الداخلي دون التأثير على بقية البرنامج.
4. **تسهيل الصيانة** — كل Class مسؤول عن بياناته.

### كيف؟
1. اجعل الـ Fields `private`.
2. وفّر `public` Getters للقراءة.
3. وفّر `public` Setters للكتابة مع Validation.
4. لا تسمح بالوصول المباشر للـ Fields من خارج الـ Class.

---

## المشكلة التي يحلها

```java
// ❌ بدون Encapsulation — كارثة!
public class StudentBad {
    public String name;
    public double gpa;
}
// أي كود يمكنه: student.gpa = -999;
```

بدون Encapsulation، أي جزء من البرنامج يمكنه تعديل البيانات بشكل خاطئ، مما يؤدي إلى:
- بيانات فاسدة (Corrupted Data)
- صعوبة تتبع الأخطاء (Debugging Nightmare)
- كسر مبدأ **Information Hiding**

---

## مثال من الواقع

| الواقع | البرمجة |
|--------|---------|
| جهاز التحكم عن بُعد | Public Interface (أزرار محددة) |
| الدوائر الداخلية للتلفاز | Private Implementation |
| لا تفتح التلفاز لتغيير القناة | لا تعدّل Fields مباشرة |

---

## مثال Java كامل

```java
/**
 * مثال كامل يوضح Encapsulation في نظام طلاب
 */
public class Student {
    // ─── Fields خاصة — لا وصول مباشر ───
    private String name;       // اسم الطالب
    private String studentId;  // الرقم الجامعي
    private double gpa;        // المعدل التراكمي
    private int age;           // العمر

    // ─── Constructor ───
    public Student(String name, String studentId, double gpa, int age) {
        this.name = name;
        setStudentId(studentId);  // نستخدم Setter للتحقق
        setGpa(gpa);
        setAge(age);
    }

    // ─── Getters — للقراءة فقط ───
    public String getName() {
        return name;  // إرجاع نسخة — الاسم String immutable فلا مشكلة
    }

    public String getStudentId() {
        return studentId;
    }

    public double getGpa() {
        return gpa;
    }

    public int getAge() {
        return age;
    }

    // ─── Setters — مع Validation ───
    public void setGpa(double gpa) {
        if (gpa < 0.0 || gpa > 4.0) {
            throw new IllegalArgumentException(
                "المعدل يجب أن يكون بين 0.0 و 4.0، القيمة: " + gpa
            );
        }
        this.gpa = gpa;  // this يميز بين Parameter والـ Field
    }

    public void setAge(int age) {
        if (age < 16 || age > 100) {
            throw new IllegalArgumentException("عمر غير منطقي: " + age);
        }
        this.age = age;
    }

    public void setStudentId(String studentId) {
        if (studentId == null || !studentId.matches("\\d{8}")) {
            throw new IllegalArgumentException("الرقم الجامعي يجب أن يكون 8 أرقام");
        }
        this.studentId = studentId;
    }

    // ─── Business Logic داخل الـ Class ───
    public String getGradeLevel() {
        if (gpa >= 3.5) return "ممتاز";
        if (gpa >= 2.5) return "جيد";
        if (gpa >= 1.5) return "مقبول";
        return "ضعيف";
    }

    @Override
    public String toString() {
        return String.format("طالب[%s] %s — GPA: %.2f (%s)",
            studentId, name, gpa, getGradeLevel());
    }
}

// ─── الاستخدام ───
class EncapsulationDemo {
    public static void main(String[] args) {
        Student s = new Student("أحمد محمد", "20210001", 3.75, 20);
        System.out.println(s);
        // s.gpa = -5;     // ❌ خطأ compile-time — gpa is private
        s.setGpa(3.9);     // ✅ عبر واجهة محكومة
        System.out.println(s.getGradeLevel());
    }
}
```

---

## رسومات ASCII

```
  بدون Encapsulation                 مع Encapsulation
  ┌─────────────────┐               ┌─────────────────────────┐
  │   Student       │               │       Student           │
  │ ┌─────────────┐ │               │  ┌───────────────────┐  │
  │ │ name (public)│◄── أي كود     │  │ name (private)    │  │
  │ │ gpa (public) │◄── يعدّل       │  │ gpa (private)     │  │
  │ └─────────────┘ │    مباشرة!    │  └─────────┬─────────┘  │
  └─────────────────┘               │            │            │
                                    │   ┌────────▼────────┐  │
                                    │   │ getGpa()        │  │
                                    │   │ setGpa(val)     │◄─┼── واجهة
                                    │   │ getGradeLevel() │  │   محكومة
                                    │   └─────────────────┘  │
                                    └─────────────────────────┘
```

---

## UML بسيط

```
┌─────────────────────────────────────┐
│              Student                │
├─────────────────────────────────────┤
│ - name: String        «private»     │
│ - studentId: String   «private»     │
│ - gpa: double         «private»     │
│ - age: int            «private»     │
├─────────────────────────────────────┤
│ + Student(name, id, gpa, age)       │
│ + getName(): String                 │
│ + getGpa(): double                  │
│ + setGpa(gpa: double): void         │
│ + setAge(age: int): void            │
│ + getGradeLevel(): String           │
│ + toString(): String                │
└─────────────────────────────────────┘
         ▲
         │ يتعامل معها فقط عبر
         │ Methods العامة
    ┌────┴────┐
    │ main()  │
    └─────────┘
```

---

## مقارنات

| الجانب | بدون Encapsulation | مع Encapsulation |
|--------|-------------------|------------------|
| الوصول للبيانات | مباشر (`public`) | عبر Methods |
| التحقق من القيم | مستحيل | في Setters |
| تغيير التنفيذ | يكسر الكود الخارجي | آمن — الواجهة ثابتة |
| الأمان | ضعيف | قوي |
| الصيانة | صعبة | سهلة |

راجع أيضًا: [[Comparisons/Class vs Object|Class vs Object]] | [[07 Inheritance/01 - ما هو Inheritance|Inheritance]]

---

## أشهر الأخطاء

1. **جعل كل شيء `public`** — يُلغي فائدة Encapsulation.
2. **Setters بدون Validation** — لا فرق عن `public` field.
3. **إرجاع مرجع mutable مباشرة** — يمكن تعديل البيانات عبر المرجع:
   ```java
   // ❌ خطر
   public List<String> getCourses() { return courses; }
   // ✅ آمن
   public List<String> getCourses() { return Collections.unmodifiableList(courses); }
   ```
4. **خلط منطق الأعمال (Business Logic) خارج الـ Class**.
5. **نسيان `this`** عند تشابه أسماء Parameters مع Fields.

---

## متى يُستخدم؟

- **دائمًا** في أي Class يحتوي على حالة (State).
- عند بناء Domain Models (Student, Account, Product).
- في أي API تريد التحكم بكيفية قراءة/كتابة البيانات.
- عند تطبيق مبادئ [[Design Principles/S - Single Responsibility|SRP]].

---

## أسئلة

1. لماذا نجعل Fields `private` وليس `protected` دائمًا؟
2. ما الفرق بين Data Hiding و Encapsulation؟
3. هل Getter بدون Setter يُعد Encapsulation كاملاً؟ متى؟
4. كيف يتعارض Encapsulation مع مبدأ «الشفافية»؟
5. ما علاقة Encapsulation بـ [[10 Interfaces/01 - ما هي Interface|Interface]]؟

---

## تمارين

1. أنشئ Class `BankAccount` مع `balance` خاص، وMethods: `deposit`, `withdraw`, `getBalance`.
2. أضف Validation: لا سحب بمبلغ أكبر من الرصيد.
3. أنشئ Class `Temperature` يقبل فقط قيم بين -273 و 1000 درجة.
4. لماذا `java.time.LocalDate` يُعد مثالاً ممتازاً على Encapsulation؟

---

## حلول

```java
// ─── تمرين 1 و 2: BankAccount ───
public class BankAccount {
    private final String accountNumber;
    private double balance;

    public BankAccount(String accountNumber, double initialBalance) {
        if (initialBalance < 0) throw new IllegalArgumentException("رصيد ابتدائي سالب");
        this.accountNumber = accountNumber;
        this.balance = initialBalance;
    }

    public void deposit(double amount) {
        if (amount <= 0) throw new IllegalArgumentException("مبلغ الإيداع غير صالح");
        balance += amount;
    }

    public void withdraw(double amount) {
        if (amount <= 0) throw new IllegalArgumentException("مبلغ السحب غير صالح");
        if (amount > balance) throw new IllegalArgumentException("رصيد غير كافٍ");
        balance -= amount;
    }

    public double getBalance() { return balance; }

    public String getAccountNumber() { return accountNumber; }
}

// ─── تمرين 3: Temperature ───
public class Temperature {
    private double celsius;

    public void setCelsius(double celsius) {
        if (celsius < -273.15) throw new IllegalArgumentException("أقل من الصفر المطلق");
        if (celsius > 1000) throw new IllegalArgumentException("حرارة مرتفعة جداً");
        this.celsius = celsius;
    }

    public double getCelsius() { return celsius; }
    public double getFahrenheit() { return celsius * 9.0 / 5.0 + 32; }
}
```

---

← [[05 Constructors/03 - Constructor Chaining|السابق]] | [[06 Encapsulation/02 - Getters و Setters|التالي: Getters و Setters]] →

#java #oop #encapsulation #chapter-06
