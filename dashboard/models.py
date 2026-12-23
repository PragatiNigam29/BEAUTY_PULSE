
from django.db import models








class Brand(models.Model):
    brand_id = models.CharField(max_length=100, blank=True, null=True)
    brand_name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.brand_name



    def __str__(self):
        return self.brand_name


class Product(models.Model):
    product_id = models.CharField(max_length=100, unique=True)
    product_name = models.CharField(max_length=500)
    brand = models.ForeignKey(
        Brand, on_delete=models.CASCADE, related_name="products"
    )

    loves_count = models.BigIntegerField(default=0)
    rating = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    total_reviews = models.IntegerField(default=0)

    size = models.CharField(max_length=255, blank=True)
    variation_type = models.CharField(max_length=255, blank=True)
    variation_value = models.CharField(max_length=255, blank=True)
    variation_desc = models.TextField(blank=True)
    ingredients = models.TextField(blank=True)

    price_usd = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    value_price_usd = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    sale_price_usd = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    limited_edition = models.BooleanField(default=False)
    new = models.BooleanField(default=False)
    online_only = models.BooleanField(default=False)
    out_of_stock = models.BooleanField(default=False)
    sephora_exclusive = models.BooleanField(default=False)

    highlights = models.TextField(blank=True)
    primary_category = models.CharField(max_length=255, blank=True)
    secondary_category = models.CharField(max_length=255, blank=True)
    tertiary_category = models.CharField(max_length=255, blank=True)

    child_count = models.IntegerField(default=0)
    child_max_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    child_min_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return self.product_name



class Review(models.Model):
    review_id = models.BigAutoField(primary_key=True)
    source_key = models.CharField(max_length=150, unique=True, null=True, blank=True)
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="reviews"
    )

    author_id = models.CharField(max_length=100, blank=True)
    rating = models.PositiveSmallIntegerField()
    is_recommended = models.BooleanField(null=True, blank=True)

    helpfulness = models.FloatField(null=True, blank=True)
    total_feedback_count = models.IntegerField(default=0)
    total_neg_feedback_count = models.IntegerField(default=0)
    total_pos_feedback_count = models.IntegerField(default=0)

    submission_time = models.DateField(null=True, blank=True)
    review_text = models.TextField(blank=True)
    review_title = models.TextField(blank=True)

    skin_tone = models.CharField(max_length=100, blank=True)
    eye_color = models.CharField(max_length=100, blank=True)
    skin_type = models.CharField(max_length=100, blank=True)
    hair_color = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.product.product_name} - {self.rating}/5"

    def __str__(self):
        return f"{self.product.product_name} - {self.rating}/5"
