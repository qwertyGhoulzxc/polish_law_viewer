"""
year: ${dateFrom} - ${dateTo}
search: ${keyword}
only active rules: ${inForce = 1}
metadanych aktu (tytuł, data wydania, status)

calculate items and pages ${limit} ${offset}
pdf
"""

from dataclasses import dataclass, fields
from typing import Literal, Optional
from urllib.parse import quote, urlencode


@dataclass
class FilterParams:
    yearFrom: Optional[int] = None
    yearTo: Optional[int] = None
    keyword: Optional[str] = None
    inForce: Literal[0, 1, None] = None

    def generate_url_search_params(self):
        """generate dateFrom -To by year first day and last day of years"""
        params = {}
        for field in fields(self):
            val = getattr(self, field.name)
            if val is None:
                continue

            if field.name == "yearFrom":
                val = f"{val}-01-01"
                params["dateFrom"] = val
                continue

            if field.name == "yearTo":
                val = f"{val}-12-31"
                params["dateTo"] = val
                continue

            params[field.name] = val
        return urlencode(params, quote_via=quote)

    # def _validate_date(self):
    #     if self.yearTo > 2030:
    #         self.yearTo = 2030

    #     if self.yearTo < 1887:
    #         self.yearTo = 1887

    #     if self.yearFrom < 1887:
    #         self.yearFrom = 1887
