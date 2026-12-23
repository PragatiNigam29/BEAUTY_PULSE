
from django.shortcuts import render, get_object_or_404
from django.db.models import Avg, Count
from .models import Brand, Product, Review


def home(request):
    context = {
        "total_brands": Brand.objects.count(),
        "total_products": Product.objects.count(),
        "total_reviews": Review.objects.count(),

        "average_rating": Review.objects.aggregate(
            average=Avg("rating")
        )["average"],

        "featured_brands": Brand.objects.order_by("brand_name")[:8],

        "featured_products": Product.objects.order_by("-rating")[:8],
    }

    return render(request, "dashboard/home.html", context)


def brands(request):
    search_query = request.GET.get("search", "")

    all_brands = Brand.objects.order_by("brand_name")

    if search_query:
        all_brands = all_brands.filter(
            brand_name__icontains=search_query
        )

    context = {
        "all_brands": all_brands,
        "search_query": search_query,
    }

    return render(request, "dashboard/brands.html", context)


def brand_detail(request, brand_id):
    brand = get_object_or_404(Brand, id=brand_id)

    products = Product.objects.filter(
        brand=brand
    ).order_by("-rating")

    context = {
        "brand": brand,
        "products": products,
        "total_products": products.count(),
    }

    return render(request, "dashboard/brand_detail.html", context)


def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    reviews = product.reviews.order_by("-submission_time")[:20]

    context = {
        "product": product,
        "reviews": reviews,
        "total_reviews": product.reviews.count(),
    }

    return render(request, "dashboard/product_detail.html", context)


def products(request):
    search_query = request.GET.get("search", "")
    selected_brand = request.GET.get("brand", "")
    selected_category = request.GET.get("category", "")

    all_products = Product.objects.select_related(
        "brand"
    ).order_by("product_name")

    if search_query:
        all_products = all_products.filter(
            product_name__icontains=search_query
        )

    if selected_brand:
        all_products = all_products.filter(
            brand_id=selected_brand
        )

    if selected_category:
        all_products = all_products.filter(
            primary_category=selected_category
        )

    context = {
        "all_products": all_products,
        "search_query": search_query,
        "selected_brand": selected_brand,
        "selected_category": selected_category,

        "all_brands": Brand.objects.order_by("brand_name"),

        "all_categories": Product.objects.exclude(
            primary_category__isnull=True
        ).exclude(
            primary_category=""
        ).values_list(
            "primary_category", flat=True
        ).distinct().order_by("primary_category"),
    }

    return render(request, "dashboard/products.html", context)


def insights(request):
    context = {
        "average_rating": Review.objects.aggregate(
            average=Avg("rating")
        )["average"],

        "total_reviews": Review.objects.count(),

        "positive_reviews": Review.objects.filter(
            rating__gte=4
        ).count(),

        "negative_reviews": Review.objects.filter(
            rating__lte=2
        ).count(),

        "rating_distribution": Review.objects.values(
            "rating"
        ).annotate(
            total=Count("review_id")
        ).order_by("rating"),

        "top_brands": Review.objects.values(
    "product__brand__brand_name"
).annotate(
    average_rating=Avg("rating"),
    total_reviews=Count("review_id")
).filter(
    total_reviews__gte=100
).order_by("-average_rating")[:10],
    }

    return render(request, "dashboard/insights.html", context)
