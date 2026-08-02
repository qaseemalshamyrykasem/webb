---
tags: [project, java]
---

# نظام مستشفى Hospital

## الوصف

مرضى، أطباء، مواعيد مع Polymorphism و Abstraction.

## المفاهيم المطبّقة

- [[06 Encapsulation/01 - ما هو Encapsulation|Encapsulation]]
- [[07 Inheritance/01 - ما هو Inheritance|Inheritance]]
- [[13 Exception Handling/01 - try-catch-finally|Exception Handling]]
- [[14 Collections/01 - ArrayList|Collections]]

## الكود الكامل

```java
import java.util.*;

public class HospitalSystem {
    public static void main(String[] args) {
        Hospital h = new Hospital();
        Doctor d = new Surgeon("د. علي", "جراحة");
        Patient p = new Patient("فاطمة", 35);
        h.scheduleAppointment(d, p, "2026-08-15");
        d.treat(p);
    }
}

class Hospital {
    private List<Appointment> appointments = new ArrayList<>();
    public void scheduleAppointment(Doctor d, Patient p, String date) {
        appointments.add(new Appointment(d, p, date));
        System.out.println("موعد: " + p.getName() + " مع " + d.getName() + " في " + date);
    }
}

abstract class Doctor {
    protected String name, specialty;
    public Doctor(String name, String specialty) {
        this.name = name; this.specialty = specialty;
    }
    public String getName() { return name; }
    public abstract void treat(Patient p);
}

class Surgeon extends Doctor {
    public Surgeon(String name, String spec) { super(name, spec); }
    @Override public void treat(Patient p) {
        System.out.println("جراحة للمريض " + p.getName());
    }
}

class Patient {
    private String name; private int age;
    public Patient(String name, int age) { this.name = name; this.age = age; }
    public String getName() { return name; }
}

class Appointment {
    Doctor doctor; Patient patient; String date;
    Appointment(Doctor d, Patient p, String date) {
        doctor = d; patient = p; this.date = date;
    }
}
```

## تمارين إضافية

1. أضف validation للمدخلات.
2. اكتب unit tests للعمليات الأساسية.
3. وسّع النظام بميزة جديدة من اختيارك.

## روابط

- [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]]
- [[Relationships/00 - فهرس العلاقات|علاقات UML]]
