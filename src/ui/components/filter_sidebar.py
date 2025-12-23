import customtkinter as ctk

from ...constants import RANGE_OF_YEARS_FILTERS
from ...utils.filter import FilterParams


class FilterSideBar(ctk.CTkFrame):
    def __init__(
        self,
        parent,
    ):
        super().__init__(parent, width=200, corner_radius=0, fg_color="transparent")
        self.parent = parent
        title_lbl = ctk.CTkLabel(self, text="Filtry:", font=("Arial", 22, "bold"))
        title_lbl.pack(anchor="w", pady=(0, 10))
        # Search input
        self.search_entry = ctk.CTkEntry(
            self, placeholder_text="Wpisz nazwę rosporządzenia"
        )
        self.search_entry.pack(fill="x", pady=10)

        # Date filters
        date_container = ctk.CTkFrame(self, fg_color="transparent")
        date_container.pack(pady=10)
        # Year from
        self.entry_from = ctk.CTkEntry(
            date_container, placeholder_text=f"{RANGE_OF_YEARS_FILTERS[0]}", width=60
        )
        self.entry_from.pack(padx=(0, 5), side="left")

        sep = ctk.CTkLabel(date_container, text="-")
        sep.pack(side="left")
        # Year To
        self.entry_to = ctk.CTkEntry(
            date_container, placeholder_text=f"{RANGE_OF_YEARS_FILTERS[1]}", width=60
        )
        self.entry_to.pack(padx=(5, 0), side="left")

        # Checkbox is active law filter
        self.is_active_chb_state = ctk.IntVar()
        self.is_active_chb = ctk.CTkCheckBox(
            self,
            text="Obowiązujące akty prawne",
            font=("Arial", 16),
            variable=self.is_active_chb_state,
        )
        self.is_active_chb.pack(pady=10)

        apply_filters_btn = ctk.CTkButton(
            self,
            text="Zastosuj filtry",
            font=("Arial", 18),
            height=35,
            command=self._apply_filters,
        )
        apply_filters_btn.pack(fill="x")

    def _apply_filters(self, event=None):
        year_from = self.entry_from.get()
        year_to = self.entry_to.get()
        search = self.search_entry.get()
        is_active = self.is_active_chb_state.get()
        self.parent.filter_params.set_and_validate_data(
            year_from, year_to, search, is_active
        )
        self._update_years_entries_after_validation()
        self.parent.request_data()

    def _update_years_entries_after_validation(self):
        filters: FilterParams = self.parent.filter_params
        self.entry_from.delete(0, "end")
        self.entry_from.insert(0, filters.year_from)
        self.entry_to.delete(0, "end")
        self.entry_to.insert(0, filters.year_to)


# TODO: filters years from - to and search
