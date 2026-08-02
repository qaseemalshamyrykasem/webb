# DRY — Don't Repeat Yourself

## الشرح

لا تكرر المنطق — استخرج methods مشتركة.

```java
void validateAge(int a){ if(a<0||a>120) throw new IllegalArgumentException(); }
```
