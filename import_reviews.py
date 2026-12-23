
import os
import django
import pandas as pd
from pathlib import Path

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from dashboard.models import Product, Review

BASE_DIR = Path(__file__).resolve().parent.parent

CSV_FILES = [
    "reviews_0-250.csv",
    "reviews_250-500.csv",
    "reviews_500-750.csv",
    "reviews_750-1250.csv",
    "reviews_1250-end.csv",
]

BATCH_SIZE = 5000


def clean(value):
    if pd.isna(value):
        return None
    return value


def clean_text(value):
    value = clean(value)
    return "" if value is None else str(value)


def clean_integer(value, default=0):
    value = clean(value)
    return default if value is None else int(value)


def clean_recommended(value):
    value = clean(value)
    if value is None:
        return None
    return bool(int(value))


product_map = dict(
    Product.objects.values_list("product_id", "id")
)

print("Starting review import...")

total_imported = 0
total_skipped = 0

for filename in CSV_FILES:

    file_path = BASE_DIR / filename
    print(f"\nProcessing: {filename}")

    for chunk in pd.read_csv(file_path, chunksize=BATCH_SIZE):

        reviews_batch = []

        for _, row in chunk.iterrows():

            product_id = clean_text(row["product_id"])

            if not product_id or product_id not in product_map:
                total_skipped += 1
                continue

            rating = clean(row["rating"])

            if rating is None:
                total_skipped += 1
                continue

            source_key = (
                filename + ":" + clean_text(row["Unnamed: 0"])
            )

            submission_time = clean(row["submission_time"])

            if submission_time is not None:
                submission_time = pd.to_datetime(
                    submission_time, errors="coerce"
                )

                if pd.isna(submission_time):
                    submission_time = None
                else:
                    submission_time = submission_time.date()

            helpfulness = clean(row["helpfulness"])

            if helpfulness is not None:
                helpfulness = float(helpfulness)

            reviews_batch.append(
                Review(
                    source_key=source_key,
                    product_id=product_map[product_id],
                    author_id=clean_text(row["author_id"]),
                    rating=int(rating),
                    is_recommended=clean_recommended(
                        row["is_recommended"]
                    ),
                    helpfulness=helpfulness,
                    total_feedback_count=clean_integer(
                        row["total_feedback_count"]
                    ),
                    total_neg_feedback_count=clean_integer(
                        row["total_neg_feedback_count"]
                    ),
                    total_pos_feedback_count=clean_integer(
                        row["total_pos_feedback_count"]
                    ),
                    submission_time=submission_time,
                    review_text=clean_text(row["review_text"]),
                    review_title=clean_text(row["review_title"]),
                    skin_tone=clean_text(row["skin_tone"]),
                    eye_color=clean_text(row["eye_color"]),
                    skin_type=clean_text(row["skin_type"]),
                    hair_color=clean_text(row["hair_color"]),
                )
            )

        Review.objects.bulk_create(
            reviews_batch,
            batch_size=BATCH_SIZE,
            ignore_conflicts=True
        )

        total_imported += len(reviews_batch)

        print(
            f"Processed batch. Prepared: {total_imported}"
        )

print("\nReview import process completed!")
print("Prepared reviews:", total_imported)
print("Skipped reviews:", total_skipped)
print("Total reviews in database:", Review.objects.count())
