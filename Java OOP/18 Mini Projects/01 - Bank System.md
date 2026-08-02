---
tags: [project, java]
---

# نظام بنكي Bank System

## الوصف

إدارة حسابات، إيداع، سحب، وتحويل مع Encapsulation و Custom Exceptions.

## المفاهيم المطبّقة

- [[06 Encapsulation/01 - ما هو Encapsulation|Encapsulation]]
- [[07 Inheritance/01 - ما هو Inheritance|Inheritance]]
- [[13 Exception Handling/01 - try-catch-finally|Exception Handling]]
- [[14 Collections/01 - ArrayList|Collections]]

## الكود الكامل

```java
import java.util.*;

public class BankSystem {
    public static void main(String[] args) throws InsufficientFundsException {
        Bank bank = new Bank();
        Account a1 = bank.createAccount("أحمد", 1000);
        Account a2 = bank.createAccount("سارة", 500);
        a1.transfer(a2, 200);
        System.out.println(a1);
        System.out.println(a2);
    }
}

class Bank {
    private List<Account> accounts = new ArrayList<>();
    private int nextId = 1000;

    public Account createAccount(String name, double initial) {
        Account acc = new Account(nextId++, name, initial);
        accounts.add(acc);
        return acc;
    }
}

class Account {
    private final int id;
    private String holder;
    private double balance;

    public Account(int id, String holder, double balance) {
        this.id = id;
        this.holder = holder;
        this.balance = balance;
    }

    public void deposit(double amount) {
        if (amount <= 0) throw new IllegalArgumentException("مبلغ غير صالح");
        balance += amount;
    }

    public void withdraw(double amount) throws InsufficientFundsException {
        if (amount > balance) throw new InsufficientFundsException("رصيد غير كافٍ");
        balance -= amount;
    }

    public void transfer(Account other, double amount) throws InsufficientFundsException {
        this.withdraw(amount);
        other.deposit(amount);
    }

    @Override
    public String toString() {
        return "حساب #" + id + " — " + holder + ": " + balance + " ر.س";
    }
}

class InsufficientFundsException extends Exception {
    public InsufficientFundsException(String msg) { super(msg); }
}
```

## تمارين إضافية

1. أضف validation للمدخلات.
2. اكتب unit tests للعمليات الأساسية.
3. وسّع النظام بميزة جديدة من اختيارك.

## روابط

- [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]]
- [[Relationships/00 - فهرس العلاقات|علاقات UML]]
