from app import app

def test_home_page():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_cart_page():
    client = app.test_client()
    response = client.get("/cart")
    assert response.status_code == 200

def test_add_to_cart():
    client = app.test_client()
    response = client.get("/add/1")
    assert response.status_code == 302

def test_clear_cart():
    client = app.test_client()
    client.get("/add/1")
    response = client.get("/clear")
    assert response.status_code == 302
