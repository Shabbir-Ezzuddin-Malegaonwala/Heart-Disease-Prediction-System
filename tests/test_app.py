import pytest

from app import app
from fields import FIELDS

DEFAULTS = {field["name"]: str(field["default"]) for field in FIELDS}


@pytest.fixture
def client():
    return app.test_client()


@pytest.fixture
def estimate(client):
    def send(**changes):
        response = client.post("/", data=DEFAULTS | changes)
        assert response.status_code == 200
        page = response.get_data(as_text=True)
        return page.split('aria-live="polite">')[1].split('class="note"')[0]

    return send


def test_home_page_shows_every_question(client):
    page = client.get("/").get_data(as_text=True)
    for field in FIELDS:
        assert f'name="{field["name"]}"' in page


def test_clear_warning_signs_raise_the_risk(estimate):
    sick = {"CP Level": "0", "Exang Levels": "1", "CA Levels": "3", "Thal Levels": "3", "Thalach Levels": "100", "Old Peak History Recorded": "3"}
    assert "Lower" in estimate()
    assert "Higher" in estimate(**sick)


@pytest.mark.parametrize("field", FIELDS, ids=lambda field: field["name"])
@pytest.mark.parametrize("bad", ["", "nan", "999999999", "<script>"])
def test_bad_answers_are_refused(client, field, bad):
    response = client.post("/", data=DEFAULTS | {field["name"]: bad})
    page = response.get_data(as_text=True)
    assert response.status_code == 400
    assert "Please check the form" in page
    assert "<script>" not in page
