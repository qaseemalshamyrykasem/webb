---
tags: [project, java]
---

# إدارة موظفين Employee Management

## الوصف

موظفون بدوام كامل وجزئي مع Inheritance و Interface.

## المفاهيم المطبّقة

- [[06 Encapsulation/01 - ما هو Encapsulation|Encapsulation]]
- [[07 Inheritance/01 - ما هو Inheritance|Inheritance]]
- [[13 Exception Handling/01 - try-catch-finally|Exception Handling]]
- [[14 Collections/01 - ArrayList|Collections]]

## الكود الكامل

```java
import java.util.*;

public class EmployeeManagement {
    public static void main(String[] args) {
        Company c = new Company();
        c.addEmployee(new FullTimeEmployee("نورة", 8000));
        c.addEmployee(new PartTimeEmployee("يوسف", 50, 80));
        c.printPayroll();
    }
}

interface Payable { double calculateSalary(); }

abstract class Employee implements Payable {
    protected String name;
    public Employee(String name) { this.name = name; }
    public String getName() { return name; }
}

class FullTimeEmployee extends Employee {
    private double monthlySalary;
    public FullTimeEmployee(String name, double salary) {
        super(name); monthlySalary = salary;
    }
    @Override public double calculateSalary() { return monthlySalary; }
}

class PartTimeEmployee extends Employee {
    private double hourlyRate; private int hours;
    public PartTimeEmployee(String name, double rate, int hours) {
        super(name); hourlyRate = rate; this.hours = hours;
    }
    @Override public double calculateSalary() { return hourlyRate * hours; }
}

class Company {
    private List<Employee> employees = new ArrayList<>();
    public void addEmployee(Employee e) { employees.add(e); }
    public void printPayroll() {
        employees.forEach(e ->
            System.out.println(e.getName() + ": " + e.calculateSalary() + " ر.س"));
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
