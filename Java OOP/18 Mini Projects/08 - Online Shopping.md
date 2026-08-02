---
tags: [project, java]
---

# تسوق إلكتروني Online Shopping

## الوصف

منتجات، سلة، طلبات مع Interface و Lambda.

## المفاهيم المطبّقة

- [[06 Encapsulation/01 - ما هو Encapsulation|Encapsulation]]
- [[07 Inheritance/01 - ما هو Inheritance|Inheritance]]
- [[13 Exception Handling/01 - try-catch-finally|Exception Handling]]
- [[14 Collections/01 - ArrayList|Collections]]

## الكود الكامل

```java
import java.util.*;
import java.util.stream.*;

public class OnlineShopping {
    public static void main(String[] args) {
        Shop shop = new Shop();
        shop.addProduct(new Product("لابتوب", 3500));
        shop.addProduct(new Product("فأرة", 80));
        shop.addProduct(new Product("لوحة مفاتيح", 200));

        Cart cart = new Cart();
        cart.add(shop.findProduct("لابتوب"));
        cart.add(shop.findProduct("فأرة"));

        Order order = cart.checkout("أحمد");
        order.printInvoice();

        double total = shop.getProducts().stream()
            .filter(p -> p.getPrice() > 100)
            .mapToDouble(Product::getPrice)
            .sum();
        System.out.println("قيمة المنتجات >100: " + total);
    }
}

class Shop {
    private List<Product> products = new ArrayList<>();
    public void addProduct(Product p) { products.add(p); }
    public Product findProduct(String name) {
        return products.stream().filter(p -> p.getName().equals(name)).findFirst().orElse(null);
    }
    public List<Product> getProducts() { return products; }
}

class Product {
    private String name; private double price;
    public Product(String name, double price) { this.name=name; this.price=price; }
    public String getName() { return name; }
    public double getPrice() { return price; }
}

class Cart {
    private List<Product> items = new ArrayList<>();
    public void add(Product p) { if (p != null) items.add(p); }
    public Order checkout(String customer) {
        return new Order(customer, new ArrayList<>(items));
    }
}

class Order {
    private String customer; private List<Product> items;
    public Order(String customer, List<Product> items) {
        this.customer = customer; this.items = items;
    }
    public void printInvoice() {
        System.out.println("فاتورة — " + customer);
        items.forEach(p -> System.out.println("  " + p.getName() + ": " + p.getPrice()));
        double total = items.stream().mapToDouble(Product::getPrice).sum();
        System.out.println("الإجمالي: " + total + " ر.س");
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
