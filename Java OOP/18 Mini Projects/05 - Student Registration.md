---
tags: [project, java]
---

# تسجيل طلاب Student Registration

## الوصف

تسجيل مقررات، حساب GPA، مع Encapsulation و HashMap.

## المفاهيم المطبّقة

- [[06 Encapsulation/01 - ما هو Encapsulation|Encapsulation]]
- [[07 Inheritance/01 - ما هو Inheritance|Inheritance]]
- [[13 Exception Handling/01 - try-catch-finally|Exception Handling]]
- [[14 Collections/01 - ArrayList|Collections]]

## الكود الكامل

```java
import java.util.*;

public class StudentRegistration {
    public static void main(String[] args) {
        Registrar reg = new Registrar();
        Student s = reg.enrollStudent("مريم", 2024001);
        s.registerCourse("CS101", 3, 95);
        s.registerCourse("MATH201", 3, 88);
        System.out.println(s.getName() + " GPA: " + String.format("%.2f", s.getGPA()));
    }
}

class Registrar {
    private Map<Integer, Student> students = new HashMap<>();
    public Student enrollStudent(String name, int id) {
        Student s = new Student(name, id);
        students.put(id, s);
        return s;
    }
}

class Student {
    private String name; private int id;
    private Map<String, CourseGrade> courses = new HashMap<>();

    public Student(String name, int id) { this.name = name; this.id = id; }
    public String getName() { return name; }

    public void registerCourse(String code, int credits, int grade) {
        courses.put(code, new CourseGrade(credits, grade));
    }

    public double getGPA() {
        int totalCredits = 0; double weighted = 0;
        for (CourseGrade cg : courses.values()) {
            totalCredits += cg.credits;
            weighted += cg.grade * cg.credits;
        }
        return totalCredits == 0 ? 0 : weighted / totalCredits;
    }
}

class CourseGrade {
    int credits, grade;
    CourseGrade(int c, int g) { credits = c; grade = g; }
}
```

## تمارين إضافية

1. أضف validation للمدخلات.
2. اكتب unit tests للعمليات الأساسية.
3. وسّع النظام بميزة جديدة من اختيارك.

## روابط

- [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]]
- [[Relationships/00 - فهرس العلاقات|علاقات UML]]
