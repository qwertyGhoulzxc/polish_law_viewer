from src.services.laws import LawService
from src.utils.filter import FilterParams


def main():
    filters = FilterParams(2020, 2024)
    search_params = filters.generate_url_search_params()
    law_service = LawService()
    data = law_service.get_laws_by_query(search_params)
    print(data)


if __name__ == "__main__":
    main()
