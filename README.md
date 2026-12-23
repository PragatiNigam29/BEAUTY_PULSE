# BeautyPulse 💄

### Beauty Product & Customer Review Intelligence Platform

BeautyPulse is a data-driven web application designed to explore beauty brands, products, customer reviews, and product ratings. It transforms large-scale customer review data into meaningful insights to help understand customer preferences and product performance.

## Features

- **Dashboard:** Overview of total brands, products, reviews, and average ratings.
- **Brand Explorer:** Browse and search beauty brands.
- **Product Explorer:** Search and filter products by brand and category.
- **Product Details:** Explore product information and available customer reviews.
- **Analytics & Insights:** View rating distributions, customer sentiment indicators, and top-performing brands.
- **Responsive Design:** Accessible across desktop and mobile devices.

## Tech Stack

- **Backend:** Python, Django
- **Database:** PostgreSQL
- **Frontend:** HTML, CSS
- **Data Analysis:** Python, Pandas
- **Data Visualization:** Power BI
- **Version Control:** Git & GitHub

## Project Structure

```text
BEAUTY_PULSE/
│
├── config/
├── dashboard/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── import_products.py
├── import_reviews.py
├── requirements.txt
├── manage.py
└── .gitignore
```

## Dataset Overview

The project uses beauty product information and customer review data.

- 304 Brands
- 8,494 Products
- 1,094,411 Customer Reviews

The original CSV datasets are maintained separately and are not included in this repository.

## Local Setup

1. Clone the repository:

```bash
git clone https://github.com/PragatiNigam29/BEAUTY_PULSE.git
cd BEAUTY_PULSE
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
