from src.utils.filter import FilterParams


def test_generate_url_search_params():
    law_filters = FilterParams(2020, 2024, "smt_law", 0)
    search_params = law_filters.generate_url_search_params()
    assert (
        search_params
        == "yearFrom=2020-01-01&yearTo=2024-12-31&keywords=smt_law&inForce=0"
    )


def test_generate_url_search_params_keywords_with_spaces():
    law_filters = FilterParams(2020, 2024, "smt law", 0)
    search_params = law_filters.generate_url_search_params()
    assert (
        search_params
        == "yearFrom=2020-01-01&yearTo=2024-12-31&keywords=smt%20law&inForce=0"
    )


def test_generate_url_search_params_with_none_field():
    law_filters = FilterParams(2020, 2024, inForce=0)
    search_params = law_filters.generate_url_search_params()
    assert search_params == "yearFrom=2020-01-01&yearTo=2024-12-31&inForce=0"


def test_generate_url_search_params_with_none_obj():
    law_filters = FilterParams()
    search_params = law_filters.generate_url_search_params()
    assert search_params == "inForce=1"
