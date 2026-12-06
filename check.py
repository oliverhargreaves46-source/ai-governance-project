from app.privacy import mask_pii
from app.human_review import check_human_review

print("Проверка PII (маскировка):")
print(mask_pii("Мой email: test@mail.com, телефон: +79991234567"))

print("\nПроверка Human Review:")
print(check_human_review("Can I get a loan?"))

print(check_human_review("How are you?"))