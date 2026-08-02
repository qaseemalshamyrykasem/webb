---
tags: [project, java]
---

# جهاز صراف ATM

## الوصف

بطاقات، PIN، سحب وإيداع مع Exception Handling.

## المفاهيم المطبّقة

- [[06 Encapsulation/01 - ما هو Encapsulation|Encapsulation]]
- [[07 Inheritance/01 - ما هو Inheritance|Inheritance]]
- [[13 Exception Handling/01 - try-catch-finally|Exception Handling]]
- [[14 Collections/01 - ArrayList|Collections]]

## الكود الكامل

```java
public class ATMSystem {
    public static void main(String[] args) {
        ATM atm = new ATM();
        Card card = new Card("1234-5678", "1234", 5000);
        try {
            atm.authenticate(card, "1234");
            atm.withdraw(card, 1500);
            atm.deposit(card, 500);
            System.out.println("الرصيد: " + card.getBalance());
        } catch (InvalidPinException | InsufficientFundsException e) {
            System.out.println("خطأ: " + e.getMessage());
        }
    }
}

class ATM {
    public void authenticate(Card card, String pin) throws InvalidPinException {
        if (!card.validatePin(pin)) throw new InvalidPinException("PIN خاطئ");
        System.out.println("تم التحقق");
    }
    public void withdraw(Card card, double amount) throws InsufficientFundsException {
        card.withdraw(amount);
        System.out.println("سحب: " + amount);
    }
    public void deposit(Card card, double amount) {
        card.deposit(amount);
        System.out.println("إيداع: " + amount);
    }
}

class Card {
    private String number, pin; private double balance;
    public Card(String number, String pin, double balance) {
        this.number = number; this.pin = pin; this.balance = balance;
    }
    public boolean validatePin(String p) { return pin.equals(p); }
    public void withdraw(double amt) throws InsufficientFundsException {
        if (amt > balance) throw new InsufficientFundsException("رصيد غير كافٍ");
        balance -= amt;
    }
    public void deposit(double amt) { balance += amt; }
    public double getBalance() { return balance; }
}

class InvalidPinException extends Exception {
    public InvalidPinException(String m) { super(m); }
}
class InsufficientFundsException extends Exception {
    public InsufficientFundsException(String m) { super(m); }
}
```

## تمارين إضافية

1. أضف validation للمدخلات.
2. اكتب unit tests للعمليات الأساسية.
3. وسّع النظام بميزة جديدة من اختيارك.

## روابط

- [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]]
- [[Relationships/00 - فهرس العلاقات|علاقات UML]]
