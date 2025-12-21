from src.services.laws import LawService
from src.utils.filter import FilterParams


def main():
    filters = FilterParams(
        keyword="szkolnictwo",
    )
    search_params = filters.generate_url_search_params()
    law_service = LawService()
    data = law_service.get_laws_by_query(search_params)
    law_service.download_law(data[5])


if __name__ == "__main__":
    main()
