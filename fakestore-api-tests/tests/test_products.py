import pytest

def test_get_all_products(api):
    response = api.get("/products")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)

    required_fields = {"id", "title", "price", "category", "image", "rating"}

    for product in data:
        assert required_fields.issubset(product.keys())


def test_get_single_product(api):
    response = api.get("/products/1")
    assert response.status_code == 200

    product = response.json()
    assert product["id"] == 1
    assert isinstance(product["title"], str)


def test_create_product(api):
    payload = {
        "title": "Test Product",
        "price": 10.5,
        "description": "Test Description",
        "image": "https://i.pravatar.cc",
        "category": "electronics"
    }

    response = api.post("/products", payload)
    assert response.status_code == 200 or response.status_code == 201

    data = response.json()
    assert "id" in data
    assert data["title"] == payload["title"]


def test_get_invalid_product(api):
    response = api.get("/products/99999")
    
    # Fakestore returns empty object instead of 404 sometimes
    assert response.status_code in [200, 404]

    if response.status_code == 200:
        assert response.json() == {}