# products_api

A small Django REST Framework project for learning `GenericAPIView` and DRF mixins.

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/products/` for the DRF Browsable API.

## Endpoints

- `GET /products/` lists products.
- `POST /products/` creates a product with `name`, `price`, and `stock`.
- `GET /products/<id>/` retrieves one product.
- `PUT /products/<id>/` updates one product.
- `DELETE /products/<id>/` deletes one product.

The active implementation uses `GenericAPIView` with `ListModelMixin`, `CreateModelMixin`, `RetrieveModelMixin`, `UpdateModelMixin`, and `DestroyModelMixin`. The same `products/views.py` file also contains the shorter equivalent `ListCreateAPIView` and `RetrieveUpdateDestroyAPIView` classes. The URL comments show how to switch between them.