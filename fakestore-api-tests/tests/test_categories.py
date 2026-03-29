def test_get_categories(api):
    response = api.get("/products/categories")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_products_by_category(api):
    category = "electronics"

    response = api.get(f"/products/category/{category}")
    assert response.status_code == 200

    products = response.json()
    assert isinstance(products, list)

    for product in products:
        assert product["category"] == category