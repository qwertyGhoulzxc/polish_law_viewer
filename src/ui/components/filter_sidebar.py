import customtkinter as ctk

from ...constants import RANGE_OF_YEARS_FILTERS
from ...utils.filter import FilterParams


class FilterSideBar(ctk.CTkFrame):
    """
    Sidebar  UI component for filtering laws.

    Displays:
        - Text input for search law by title.
        - Year range (2 inputs) filter (from - to).
        - Checkbox for active filters only.
        - Apply filters button.

    Args:
        parent_place (ctk.CTkFrame): Parent component where sidebar is placed.
        parent (ctk.CTkFrame): Reference to parent component, used to access filter params and request data.

    Methods:
        _apply_filters(): Button click handler. Takes filter values from interacted by user components and apply it to the application filters
        _update_years_entries_after_validation(): Edit year range inputs if provided data was incorrect or doesn't entered.
    """  # noqa: E501

    def __init__(self, parent_place, parent):
        super().__init__(parent_place, corner_radius=10, fg_color="#080b14")

        self.parent = parent
        title_lbl = ctk.CTkLabel(
            self, text="Filtry:", font=("Arial", 22, "bold"), text_color="#e9f0f5"
        )
        title_lbl.pack(anchor="w", pady=(15, 10), padx=15)
        # Search input
        self.search_entry = ctk.CTkEntry(
            self, placeholder_text="Wpisz nazwę rosporządzenia", fg_color="#12161f"
        )
        self.search_entry.pack(fill="x", pady=10, padx=15)

        # Date filters
        date_container = ctk.CTkFrame(self, fg_color="transparent")
        date_container.pack(pady=10)
        # Year from
        self.entry_from = ctk.CTkEntry(
            date_container,
            placeholder_text=f"{RANGE_OF_YEARS_FILTERS[0]}",
            width=60,
            fg_color="#12161f",
        )
        self.entry_from.pack(padx=(0, 5), side="left")

        sep = ctk.CTkLabel(date_container, text="-")
        sep.pack(side="left")
        # Year To
        self.entry_to = ctk.CTkEntry(
            date_container,
            placeholder_text=f"{RANGE_OF_YEARS_FILTERS[1]}",
            width=60,
            fg_color="#12161f",
        )
        self.entry_to.pack(padx=(5, 0), side="left")

        # Checkbox is active law filter
        self.is_active_chb_state = ctk.IntVar()
        self.is_active_chb = ctk.CTkCheckBox(
            self,
            text="Obowiązujące akty prawne",
            font=("Arial", 16),
            variable=self.is_active_chb_state,
            fg_color="#697dbc",
            hover_color="#5c70ad",
        )
        self.is_active_chb.pack(pady=10, padx=15)

        apply_filters_btn = ctk.CTkButton(
            self,
            text="Zastosuj filtry",
            font=("Arial", 18),
            height=35,
            command=self._apply_filters,
            fg_color="#697dbc",
            hover_color="#5c70ad",
        )
        apply_filters_btn.pack(fill="x", padx=10, pady=(10, 15))

    def _apply_filters(self, event=None) -> None:
        year_from = self.entry_from.get()
        year_to = self.entry_to.get()
        search = self.search_entry.get()
        is_active = self.is_active_chb_state.get()
        self.parent.filter_params.set_and_validate_data(
            year_from, year_to, search, is_active
        )
        self._update_years_entries_after_validation()
        self.parent.request_data(True)

    def _update_years_entries_after_validation(self) -> None:
        filters: FilterParams = self.parent.filter_params
        self.entry_from.delete(0, "end")
        self.entry_from.insert(0, filters.year_from)
        self.entry_to.delete(0, "end")
        self.entry_to.insert(0, filters.year_to)
