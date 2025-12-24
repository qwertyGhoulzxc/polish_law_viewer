from src.utils.filter import FilterParams


def test_generate_url_search_params():
    law_filters = FilterParams(2020, 2024, "smt_law", 0)
    search_params = law_filters.generate_url_search_params()
    assert (
        search_params == "dateFrom=2020-01-01&dateTo=2024-12-31&title=smt_law&inForce=0"
    )


def test_generate_url_search_params_keywords_with_spaces():
    law_filters = FilterParams(2020, 2024, "smt law", 0)
    search_params = law_filters.generate_url_search_params()
    assert (
        search_params
        == "dateFrom=2020-01-01&dateTo=2024-12-31&title=smt%20law&inForce=0"
    )


def test_generate_url_search_params_with_none_field():
    law_filters = FilterParams(2020, 2024, inForce=0)
    search_params = law_filters.generate_url_search_params()
    assert search_params == "dateFrom=2020-01-01&dateTo=2024-12-31&inForce=0"


def test_generate_url_search_params_with_none_obj():
    law_filters = FilterParams()
    search_params = law_filters.generate_url_search_params()
    assert search_params == "inForce=0"


def test_set_and_validate_correct_data():
    law_filters = FilterParams()
    law_filters.set_and_validate_data(
        year_from="1994", year_to="1999", search="health", is_active=1
    )

    assert law_filters.year_from == 1994
    assert law_filters.year_to == 1999
    assert law_filters.title == "health"
    assert law_filters.inForce == 1


def test_set_and_validate_data_with_dates_in_different_order():
    law_filters = FilterParams()
    law_filters.set_and_validate_data(
        year_from="1994", year_to="1993", search="health", is_active=1
    )

    assert law_filters.year_from == 1994
    assert law_filters.year_to == 1994
    assert law_filters.title == "health"
    assert law_filters.inForce == 1


def test_test_set_and_validate_empty_data():
    law_filters = FilterParams()
    law_filters.set_and_validate_data(year_from="", year_to="", search="", is_active=0)

    assert law_filters.year_from == 1887
    assert law_filters.year_to == 2030
    assert law_filters.title is None
    assert law_filters.inForce == 0


def test_set_and_validate_out_of_range_data():
    law_filters = FilterParams()
    law_filters.set_and_validate_data(
        year_from="1000", year_to="9999", search="", is_active=100000
    )

    assert law_filters.year_from == 1887
    assert law_filters.year_to == 2030
    assert law_filters.title is None
    assert law_filters.inForce == 0


def test_set_and_validate_with_incorrect_types_data():
    law_filters = FilterParams()
    law_filters.set_and_validate_data(
        year_from=1900, year_to="well", search="", is_active=1
    )

    assert law_filters.year_from == 1900
    assert law_filters.year_to == 2030
    assert law_filters.title is None
    assert law_filters.inForce == 1
