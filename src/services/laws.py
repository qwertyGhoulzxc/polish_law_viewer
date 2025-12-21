import requests

from src.constants import API_URL


class LawService:
    def __init__(self):
        self._limit = 10
        self._offset = 0
        self._total_count = None

    def get_laws_by_query(self, search_params: str):
        try:
            # function to get URLSearchParams
            print(search_params)
            res = requests.get(
                f"{API_URL}/eli/acts/search?limit={self._limit}&offset={self._offset}",
                search_params,
            )
            data = res.json()
            self._total_count = data["totalCount"]
            return [self._law_response(law) for law in data["items"]]

        except Exception as e:
            print(e)

    def go_to_page(self, page_number: int):
        if self._total_count is None:
            # refresh the data if it is expired or some bugs
            self.get_laws_by_query()
        new_offset = (page_number - 1) * self._limit
        if self._total_count < new_offset:
            # max page
            new_offset = self._total_count - self._total_count % self._limit
        elif new_offset < 0:
            # first page
            new_offset = 0

        self._offset = new_offset

        return self.get_laws_by_query()

    def _law_response(self, law):
        pathToPdf = f"/eli/acts/{law['ELI']}/text.pdf" if law["textPDF"] else None
        return {
            "title": law["title"],
            "status": True if law["inForce"] == "IN_FORCE" else False,
            "announcementDate": law["announcementDate"],
            "pathToPdf": pathToPdf,
        }

    @property
    def current_page(self):
        return self._offset / self._limit + 1
