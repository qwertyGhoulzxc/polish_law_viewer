from dataclasses import dataclass, fields
from typing import Literal, Optional
from urllib.parse import quote, urlencode

from ..constants import RANGE_OF_YEARS_FILTERS


@dataclass
class FilterParams:
    year_from: Optional[int] = None
    year_to: Optional[int] = None
    title: Optional[str] = None
    inForce: Literal[0, 1] = 0

    def generate_url_search_params(self):
        """generate dateFrom -To by year first day and last day of years"""
        params = {}
        for field in fields(self):
            val = getattr(self, field.name)
            if val is None:
                continue

            if field.name == "year_from":
                val = f"{val}-01-01"
                params["dateFrom"] = val
                continue

            if field.name == "year_to":
                val = f"{val}-12-31"
                params["dateTo"] = val
                continue

            params[field.name] = val
        print(params)
        return urlencode(params, quote_via=quote)

    def set_and_validate_data(
        self, year_from: str, year_to: str, search: str, isActive: Literal[0, 1]
    ):
        self._validate_dates(year_from, year_to)
        self.inForce = isActive if isActive in [0, 1] else 0
        self.title = search if len(search) > 0 else None

    def _validate_dates(self, year_from: str, year_to: str):
        min_year, max_year = RANGE_OF_YEARS_FILTERS
        try:
            year_from_int = int(year_from)
        except (ValueError, TypeError):
            year_from_int = min_year
        try:
            year_to_int = int(year_to)
        except (ValueError, TypeError):
            year_to_int = max_year

        if year_from_int > max_year:
            self.year_from = max_year
        elif year_from_int < min_year:
            self.year_from_int = min_year
        else:
            self.year_from = year_from_int

        if year_to_int > max_year:
            self.year_to = max_year
        elif year_to_int < min_year:
            self.year_to = min_year
        else:
            self.year_to = year_to_int
