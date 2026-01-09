from math import ceil
from typing import List

import requests

from src.constants import API_URL

from ..utils.write_law import write_law
from .types import TLawResponse


# TODO: return empty array if no internet connection or smt for not to break app, and make UI error handling
class LawService:
    """
    Service for fetching laws via HTTP. Downloading law PDF's.
    Supports pagination and cached search params.

    Methods:
        get_laws_by_query(search_params, is_new_filters):
        download_law(law): Download a law PDF. (staticmethod)
        go_to_page(page_number): Change _offset param via {page_number}
        get_total_pages(): Return total number of pages.
        current_page: Return current number of page.
    """

    def __init__(self):
        self._limit = 10
        self._offset = 0
        self._total_count = None
        self._cashed_search_params = None

    def get_laws_by_query(self, search_params: str, is_new_filters: bool = False):
        """
        Get laws JSON data via HTTP.GET from API.

        Args:
            search_params (str): URL search string generated via FilterParams.generate_url_search_params().
            is_new_filters (bool): Make decision to use cashed search params or from args (True = args_search_params, False = cached_search_params). If it is True resets pagination. Defaults to False.

        Returns:
            List[TLawResponse]: A list of law data transformed into TLawResponse dict.

        """  # noqa: E501

        try:
            if is_new_filters:
                self._offset = 0

            HEADERS = {
                "Accept": "application/json",
            }
            res = requests.get(
                f"{API_URL}/eli/acts/search?limit={self._limit}&offset={self._offset}&{search_params}",
                headers=HEADERS,
            )
            if "application/json" not in res.headers.get("Content-Type", ""):
                raise RuntimeError(f"Status: {res.status_code}\nBody: {res.text[:10]}")
            data = res.json()
            self._cashed_search_params = search_params
            self._total_count = data["totalCount"]
            return [self._law_response(law) for law in data["items"]]

        except requests.HTTPError:
            return []

    def _law_response(self, law) -> List[TLawResponse]:
        pathToPdf = f"/eli/acts/{law['ELI']}/text.pdf" if law["textPDF"] else None
        return {
            "id": law["address"],
            "title": law["title"],
            "status": True if law["inForce"] == "IN_FORCE" else False,
            "announcementDate": law["announcementDate"],
            "pathToPdf": pathToPdf,
        }

    @staticmethod
    def download_law(law: TLawResponse):
        try:
            res = requests.get(
                f"{API_URL}{law['pathToPdf']}",
                headers={"Accept": "application/octet-stream"},
                stream=True,
                timeout=10,
            )
            res.raise_for_status()
            write_law(res, law["id"])

        except requests.HTTPError:
            return False
        except requests.Timeout:
            return False
        except Exception:
            return False

    def go_to_page(self, page_number: int):
        if self.current_page == page_number:
            return
        if self._total_count is None:
            # refresh the data if it is expired or some bugs
            self.get_laws_by_query(self._cashed_search_params)
        new_offset = (page_number - 1) * self._limit
        if self._total_count < new_offset:
            # max page
            new_offset = self._total_count - self._total_count % self._limit
        elif new_offset < 0:
            # first page
            new_offset = 0

        self._offset = new_offset

    @property
    def current_page(self) -> int:
        return int(self._offset / self._limit + 1)

    def get_total_pages(self) -> int:
        if self._total_count is None:
            return 0
        return int(ceil(self._total_count / self._limit))
