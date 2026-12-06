from app import app

# AI-written
def test_valid_zip():
    client = app.test_client()
    page = client.get("/results?q=98105")
    assert page.status_code == 200
    assert b"Seattle" in page.data

# AI-written
def test_nonexistent_zip():
    client = app.test_client()
    page = client.get("/results?q=00000")
    assert page.status_code == 200
    assert b"find the ZIP code 00000" in page.data