# مبدأ مفتوح-مغلق OCP

## الشرح

مفتوح للتوسيع، مغلق للتعديل.

## في Java OOP

هذا المبدأ من [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]] الأساسية لبناء أنظمة قابلة للصيانة.

## مثال

```java
interface Discount { double apply(double price); }
class StudentDiscount implements Discount {
    public double apply(double p) { return p * 0.9; }
}
class PriceCalculator {
    double calc(double price, Discount d) { return d.apply(price); }
}
```

## أسئلة

1. كيف يُطبّق Open/Closed Principle في مشروعك الجامعي؟
2. ما علامة انتهاك هذا المبدأ في الكود؟

[[Design Principles/00 - فهرس المبادئ|← فهرس المبادئ]]
