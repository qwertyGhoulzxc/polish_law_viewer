import customtkinter as ctk

from ...services.laws import LawService
from ...utils.filter import FilterParams
from ..components.filter_sidebar import FilterSideBar
from ..components.law_list import LawList


class DashboardScreen(ctk.CTkFrame):
    """
    Main dashboard screen of the application.

    Displays:
        - Filters component.
        - Law List component.

    Args:
        parent (ctk.CTkFrame): Reference to parent component.

    Methods:
        request_data(): Request data via filters.

    """

    def __init__(self, parent):
        super().__init__(
            parent,
        )

        self.filter_params = FilterParams()
        self.law_service = LawService()
        self.laws = []

        filters_wrapper = ctk.CTkFrame(self, fg_color="#12161f", corner_radius=0)
        filters_wrapper.pack(side="left", expand=True, fill="both")
        self.filters = FilterSideBar(filters_wrapper, self)
        self.filters.pack(expand=True)

        self.law_list = LawList(self, self.law_service, self.request_data)
        self.law_list.pack(
            side="left",
            expand=True,
            fill="both",
        )
        self.request_data()

    def request_data(self, is_new_filters=False):
        self.laws = self.law_service.get_laws_by_query(
            self.filter_params.generate_url_search_params(), is_new_filters
        )
        self.law_list.update_laws(self.laws)
