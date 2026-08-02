# مبدأ المسؤولية الواحدة SRP

## الشرح

كل class مسؤول عن سبب واحد للتغيير.

## في Java OOP

هذا المبدأ من [[Design Principles/00 - فهرس المبادئ|مبادئ التصميم]] الأساسية لبناء أنظمة قابلة للصيانة.

## مثال

```java
// سيء: class يجمع كل شيء
class Report { void generate(){} void saveToFile(){} void sendEmail(){} }

// جيد: فصل المسؤوليات
class ReportGenerator { String generate(){ return "..."; } }
class FileSaver { void save(String r){} }
class EmailSender { void send(String r){} }
```

## أسئلة

1. كيف يُطبّق Single Responsibility Principle في مشروعك الجامعي؟
2. ما علامة انتهاك هذا المبدأ في الكود؟

[[Design Principles/00 - فهرس المبادئ|← فهرس المبادئ]]
