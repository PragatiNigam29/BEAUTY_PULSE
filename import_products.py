
import os
import django
import pandas as pd

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from dashboard.models import Brand, Product


def clean(value):
    if pd.isna(value):
        return None
    return value


def clean_text(value):
    value = clean(value)
    return "" if value is None else str(value)


def clean_number(value, default=0):
    value = clean(value)
    return default if value is None else int(value)


def clean_bool(value):
    value = clean(value)

    if value is None:
        return False

    if isinstance(value, str):
        return value.strip().lower() in ["true", "1", "yes"]

    return bool(value)


df = pd.read_csv("../product_info.csv")

print("Starting product import...")

for _, row in df.iterrows():

    brand_name = clean_text(row["brand_name"])

    if not brand_name:
        brand_name = "Unknown"

    brand, created = Brand.objects.get_or_create(
        brand_name=brand_name,
        defaults={
            "brand_id": clean_text(row["brand_id"])
        }
    )

    Product.objects.update_or_create(
        product_id=clean_text(row["product_id"]),
        defaults={
            "product_name": clean_text(row["product_name"]),
            "brand": brand,
            "loves_count": clean_number(row["loves_count"]),
            "rating": clean(row["rating"]),
            "total_reviews": clean_number(row["reviews"]),
            "size": clean_text(row["size"]),
            "variation_type": clean_text(row["variation_type"]),
            "variation_value": clean_text(row["variation_value"]),
            "variation_desc": clean_text(row["variation_desc"]),
            "ingredients": clean_text(row["ingredients"]),
            "price_usd": clean(row["price_usd"]),
            "value_price_usd": clean(row["value_price_usd"]),
            "sale_price_usd": clean(row["sale_price_usd"]),
            "limited_edition": clean_bool(row["limited_edition"]),
            "new": clean_bool(row["new"]),
            "online_only": clean_bool(row["online_only"]),
            "out_of_stock": clean_bool(row["out_of_stock"]),
            "sephora_exclusive": clean_bool(row["sephora_exclusive"]),
            "highlights": clean_text(row["highlights"]),
            "primary_category": clean_text(row["primary_category"]),
            "secondary_category": clean_text(row["secondary_category"]),
            "tertiary_category": clean_text(row["tertiary_category"]),
            "child_count": clean_number(row["child_count"]),
            "child_max_price": clean(row["child_max_price"]),
            "child_min_price": clean(row["child_min_price"]),
        }
    )

print("Product import completed!")
print("Total Brands:", Brand.objects.count())
print("Total Products:", Product.objects.count())
