from dataclasses import dataclass, fields
from typing import Literal, Optional
from urllib.parse import quote, urlencode

from ..constants import RANGE_OF_YEARS_FILTERS


@dataclass
class FilterParams:
    """
    Represents filters params with optional years (from - to), title, inForce

    Attributes:
        year_from (Optional[int]): Start year for filtering. Defaults to None.
        year_to (Optional[int]): End year for filtering. Defaults to None.
        title (Optional[str]): Title keyword for searching. Defaults to None.
        inForce (Literal[0, 1]): Param that filtering acts if it is active (0 = inactive, 1 = active)

    Methods:
        generate_url_search_params(): Generates URL search string based on the attributes.
        set_and_validate_data(year_from, year_to, search, is_active): Validate filter params before setting it in attributes.
    """  # noqa: E501

    year_from: Optional[int] = None
    year_to: Optional[int] = None
    title: Optional[str] = None
    inForce: Literal[0, 1] = 0

    def generate_url_search_params(self) -> str:
        """
        Generates URL search string based on the attributes.

        Returns:
            str: URL encoded string with filter attributes.

        """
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
        return urlencode(params, quote_via=quote)

    def set_and_validate_data(
        self, year_from: str, year_to: str, search: str, is_active: Literal[0, 1]
    ) -> None:
        """
        Validate filter params before setting it in attributes.

        Args:
            year_from (str): Start year for filtering. Will be converted to int.
            year_to (str): End year for filtering. Will be converted to int.
            search (str): Title keyword for searching.
            is_active (Literal[0, 1]): Param that filtering acts if it is active (0 = inactive, 1 = active).

        Returns:
            None
        """  # noqa: E501
        self._validate_dates(year_from, year_to)
        self.inForce = is_active if is_active in [0, 1] else 0
        self.title = search if len(search) > 0 else None

    def _validate_dates(self, year_from: str, year_to: str) -> None:
        """
        Validate dates from accessible range {RANGE_OF_YEARS_FILTERS} and after it set validated properties to the attributes.

        Args:
            year_from (str): Start year for filtering. Will be converted to int.
            year_to (str): End year for filtering. Will be converted to int.

        Returns:
            None
        """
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
            self.year_from = min_year
        else:
            self.year_from = year_from_int

        if year_to_int > max_year:
            self.year_to = max_year
        elif year_to_int < min_year:
            self.year_to = min_year
        else:
            self.year_to = year_to_int

        if year_from_int > year_to_int:
            self.year_to = year_from_int
