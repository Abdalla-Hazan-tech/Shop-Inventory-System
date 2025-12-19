# Shop Eventry - Inventory Management

This is a Django-based Shop / Supermarket Inventory Management System.

Features:
- Products (name, category, barcode, buying/selling price, stock, image)
- Stock in (with supplier link)
- Sales (POS lite) with multiple items
- Suppliers
- Reports (daily/weekly/monthly, profit, best-selling, low-stock)
- User roles: Admin and Cashier (create with management command)

Quick start (Windows cmd.EXE):

1. Create virtual environment and install deps:

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run migrations and create superuser:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py create_roles
```

3. Run server:

```bash
python manage.py runserver
```

Notes:
- This scaffold uses SQLite for development. Update `shop_eventry/settings.py` for production.
- Replace `SECRET_KEY` in `settings.py` with a secure key.
- Images require `Pillow`.

Further improvements:
- Add authentication views and login templates
- Add JS enhancements for POS (product search, add-to-cart)
- Add unit tests and CI pipeline
- Harden permissions for production

