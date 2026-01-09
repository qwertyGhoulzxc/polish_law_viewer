import requests

from src.services.laws import LawService
from src.utils.filter import FilterParams


def test_get_10_laws():
    law_service = LawService()
    filters = FilterParams(1830, 2030, None, 1)
    laws = law_service.get_laws_by_query(filters.generate_url_search_params())
    assert len(laws) == 10
    for law in laws:
        assert "id" in law
        assert "title" in law
        assert "status" in law
        assert "announcementDate" in law
        assert "pathToPdf" in law


def test_timeout_exception():
    pass


def test_download_law_success(monkeypatch):
    law = {
        "id": "law-1",
        "pathToPdf": "/fake.pdf",
    }

    class FakeResponse:
        def raise_for_status(self):
            pass

    def fake_get(*args, **kwargs):
        return FakeResponse()

    def fake_write_law(res, law_id):
        assert law_id == "law-1"

    monkeypatch.setattr("src.services.laws.requests.get", fake_get)
    monkeypatch.setattr("src.services.laws.write_law", fake_write_law)

    result = LawService.download_law(law)

    assert result is None


def test_download_law_timeout(monkeypatch):
    law = {
        "id": "law-1",
        "pathToPdf": "/fake.pdf",
    }

    def fake_get(*args, **kwargs):
        raise requests.Timeout()

    monkeypatch.setattr("src.services.laws.requests.get", fake_get)

    result = LawService.download_law(law)

    assert result is False


def test_HTTP_exception():
    pass


def test_pagination_count():
    law_service = LawService()
    law_service._total_count = 12
    assert law_service.get_total_pages() == 2
    law_service._total_count = 9
    assert law_service.get_total_pages() == 1
    law_service._total_count = 0
    assert law_service.get_total_pages() == 0


def test_current_page_counter():
    # tests on negative page or smt unnecessary because in UI user cannot enter them
    law_service = LawService()
    law_service._offset = 0
    assert law_service.current_page == 1
    law_service._offset = 170
    assert law_service.current_page == 18
