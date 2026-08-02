---
tags: [project, java]
---

# نظام مكتبة Library

## الوصف

إدارة كتب، أعضاء، واستعارة مع Inheritance و Collections.

## المفاهيم المطبّقة

- [[06 Encapsulation/01 - ما هو Encapsulation|Encapsulation]]
- [[07 Inheritance/01 - ما هو Inheritance|Inheritance]]
- [[13 Exception Handling/01 - try-catch-finally|Exception Handling]]
- [[14 Collections/01 - ArrayList|Collections]]

## الكود الكامل

```java
import java.util.*;

public class LibrarySystem {
    public static void main(String[] args) {
        Library lib = new Library();
        lib.addBook(new Book("Java OOP", "Oracle"));
        lib.addBook(new Book("Clean Code", "Martin"));
        Member m = new Member("خالد", 1);
        lib.registerMember(m);
        lib.lendBook("Java OOP", m);
        lib.printStatus();
    }
}

class Library {
    private Map<String, Book> books = new HashMap<>();
    private List<Member> members = new ArrayList<>();

    public void addBook(Book b) { books.put(b.getTitle(), b); }
    public void registerMember(Member m) { members.add(m); }

    public void lendBook(String title, Member m) {
        Book b = books.get(title);
        if (b != null && !b.isBorrowed()) {
            b.setBorrowed(true);
            m.borrowBook(b);
            System.out.println(m.getName() + " استعار " + title);
        }
    }

    public void printStatus() {
        books.values().forEach(b ->
            System.out.println(b.getTitle() + " — " + (b.isBorrowed() ? "مُعار" : "متاح")));
    }
}

class Book {
    private String title, author;
    private boolean borrowed;
    public Book(String title, String author) {
        this.title = title; this.author = author;
    }
    public String getTitle() { return title; }
    public boolean isBorrowed() { return borrowed; }
    public void setBorrowed(boolean b) { borrowed = b; }
}

class Member {
    private String name;
    private int id;
    private List<Book> borrowed = new ArrayList<>();
    public Member(String name, int id) { this.name = name; this.id = id; }
    public String getName() { return name; }
    public void borrowBook(Book b) { borrowed.add(b); }
}
```

## تمارين إضافية

1. أضف validation للمدخلات.
2. اكتب unit tests للعمليات الأساسية.
3. وسّع النظام بميزة جديدة من اختيارك.

## روابط

- [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]]
- [[Relationships/00 - فهرس العلاقات|علاقات UML]]
