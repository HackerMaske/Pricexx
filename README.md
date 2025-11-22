# PriceX - Grocery Price Comparison (Starter Django Project)

## What you get
- Django project with a `products` app
- Models: Store, Product (with image), PriceEntry
- Django admin configured to add stores, products (upload images), price entries
- Modern Bootstrap UI for browsing and product detail pages
- Local media/uploads support

## Quick start (assumes Python and pip are installed)

1. Create a virtualenv (recommended):
   ```
   python -m venv venv
   venv\Scripts\activate
   ```

2. Install Django:
   ```
   pip install django
   ```

3. Run migrations:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```

4. Create superuser:
   ```
   python manage.py createsuperuser
   ```

5. Run server:
   ```
   python manage.py runserver
   ```

6. Open admin at http://127.0.0.1:8000/admin and add Stores, Products (upload images), and Price Entries.

Media uploads are saved to the `media/` folder.

