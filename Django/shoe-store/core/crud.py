import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from decimal import Decimal
from products.models import Category, Shoe, ShoeVariant

sneakers, _ = Category.objects.get_or_create(name="Sneakers")
boots, _ = Category.objects.get_or_create(name="Boots")

Shoe.objects.create(
    name="Air Force 1",
    brand="Nike",
    category=sneakers,
    price=Decimal("1000.00"),
)

# Shoe.objects.create(
#     name="Ultraboost",
#     brand="Adidas",
#     category=sneakers,
#     price=Decimal("1500.00"),
#     stock=8,
# )

# Shoe.objects.create(
#     name="6-Inch Classic",
#     brand="Timberland",
#     category=boots,
#     price=Decimal("1200.00"),
#     stock=6,
# )

af1 = Shoe.objects.filter(name="Air Force 1").first()

if af1:
    ShoeVariant.objects.get_or_create(shoe=af1, size="42", color="White", defaults={"stock": 5})
    ShoeVariant.objects.get_or_create(shoe=af1, size="43", color="Black", defaults={"stock": 3})

    print(f"\n=== VARIANTS FOR {af1.name} ===")
    for variant in af1.variants.all():
        print(variant)

variant = ShoeVariant.objects.filter(size="42", color="White").first()

if variant:
    result = variant.delete()
    print("Deleted 1 variant:", result)


# U UDATE FROM CRUD
# shoe = Shoe.objects.filter(name="Air Force 1").first()
# if shoe:
#     shoe.shock = 25
#     shoe.price = Decimal("1150.00")
#     shoe.save() 
#     print(f"Updated: {shoe.name} -> Stock: {shoe.stock}, Price: {shoe.price}")
# else:
#     print("Air Force 1 not found")


# shoe_to_delete = Shoe.objects.filter(name="Ultraboost").first()
# if shoe_to_delete:
#     result = shoe_to_delete.delete()
#     print("Deleted:", result)
# else:
#     print("Ultraboost not found")

# print("=== CATEGORIES ===")
# for category in Category.objects.all():
#     print(f"ID: {category.id} | Name: {category.name}")

# print("\n=== SHOES ===")
# for shoe in Shoe.objects.all():
#     print(
#         f"ID: {shoe.id} | {shoe.brand} - {shoe.name} | "
#         f"Category: {shoe.category.name} | price: {shoe.price} | "
#         f"Stock: {shoe.stock} | Available: {shoe.is_availabale}"
#     )