from math import ceil
from typing import List

import requests
from requests import HTTPError, Timeout

from src.constants import API_URL

from ..utils.write_law import write_law
from .types import TLawResponse


class LawService:
    def __init__(self):
        self._limit = 10
        self._offset = 0
        self._total_count = None
        self.cashed_search_params = None

    def get_laws_by_query(self, search_params: str, is_new_filters: bool = False):
        try:
            # function to get URLSearchParams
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
                raise RuntimeError(
                    "WAF blocked request.\n"
                    f"Status: {res.status_code}\n"
                    f"Body: {res.text[:10]}"
                )
            data = res.json()
            self.cashed_search_params = search_params
            self._total_count = data["totalCount"]
            return [self._law_response(law) for law in data["items"]]

        except HTTPError as e:
            print(e)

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

        except HTTPError as e:
            print(f"HTTP Error: {e}")
        except Timeout:
            print("Timeout error")
        except Exception as e:
            print(e)

    def go_to_page(self, page_number: int):
        if self.current_page == page_number:
            return
        print(f"go to page: {self.cashed_search_params}")
        if self._total_count is None:
            # refresh the data if it is expired or some bugs
            self.get_laws_by_query(self.cashed_search_params)
        new_offset = (page_number - 1) * self._limit
        if self._total_count < new_offset:
            # max page
            new_offset = self._total_count - self._total_count % self._limit
        elif new_offset < 0:
            # first page
            new_offset = 0

        self._offset = new_offset

        return self.get_laws_by_query(self.cashed_search_params)

    @property
    def current_page(self):
        return int(self._offset / self._limit + 1)

    def get_total_pages(self):
        if self._total_count is None:
            return 0
        return int(ceil(self._total_count / self._limit))
