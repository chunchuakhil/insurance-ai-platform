def test_get_nonexistent_customer(client):
    response = client.get("/customers/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Customer not found"


def test_create_customer(client):
    response = client.post(
        "/customers/",
        json={
            "full_name": "Test Customer",
            "email": "test.customer@example.com",
            "phone_number": "9876543210",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["full_name"] == "Test Customer"
    assert data["email"] == "test.customer@example.com"
    assert data["phone_number"] == "9876543210"
    assert "id" in data


def test_get_customer(client):
    create_response = client.post(
        "/customers/",
        json={
            "full_name": "John Smith",
            "email": "john.get@example.com",
            "phone_number": "9876543210",
        },
    )

    customer_id = create_response.json()["id"]

    response = client.get(f"/customers/{customer_id}")

    assert response.status_code == 200
    assert response.json()["id"] == customer_id
    assert response.json()["full_name"] == "John Smith"
    assert response.json()["phone_number"] == "9876543210"


def test_update_customer(client):
    create_response = client.post(
        "/customers/",
        json={
            "full_name": "John Smith",
            "email": "john.update@example.com",
            "phone_number": "9876543210",
        },
    )

    customer_id = create_response.json()["id"]

    update_response = client.put(
        f"/customers/{customer_id}",
        json={
            "full_name": "John Updated",
            "email": "john.update@example.com",
            "phone_number": "9123456780",
        },
    )

    assert update_response.status_code == 200
    assert update_response.json()["full_name"] == "John Updated"
    assert update_response.json()["phone_number"] == "9123456780"


def test_delete_customer(client):
    create_response = client.post(
        "/customers/",
        json={
            "full_name": "John Smith",
            "email": "john.delete@example.com",
            "phone_number": "9876543210",
        },
    )

    customer_id = create_response.json()["id"]

    delete_response = client.delete(f"/customers/{customer_id}")

    assert delete_response.status_code == 200

    get_response = client.get(f"/customers/{customer_id}")

    assert get_response.status_code == 404


def test_create_customer_with_duplicate_email(client):
    payload = {
        "full_name": "John Smith",
        "email": "duplicate@example.com",
        "phone_number": "9876543210",
    }

    first_response = client.post("/customers/", json=payload)
    assert first_response.status_code == 201

    second_response = client.post("/customers/", json=payload)
    assert second_response.status_code == 409
    assert second_response.json()["detail"] == "Customer email already exists"


def test_get_missing_customer_returns_404(client):
    response = client.get("/customers/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Customer not found"


def test_delete_missing_customer_returns_404(client):
    response = client.delete("/customers/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Customer not found"
