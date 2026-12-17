def test_create_customer_with_invalid_email(client):
    response = client.post(
        "/customers/",
        json={
            "full_name": "John Smith",
            "email": "invalid-email",
            "phone_number": "9876543210",
        },
    )

    assert response.status_code == 422
