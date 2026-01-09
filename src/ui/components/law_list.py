from typing import List

import customtkinter as ctk

from ...services.types import TLawResponse
from .law_item import LawItem
from .pagination import Pagination


class LawList(ctk.CTkScrollableFrame):
    """
    Law List UI component show laws and pagination.

    Displays:
        - List of Law Item components
        - Pagination component

    Args:
        parent (ctk.CTkFrame): Reference to parent component.
        law_service (LawService): For props drilling into Pagination component.
        request_data (DashboardScreen.request_data): For props drilling into Pagination component.


    Methods:
        render(): Destroy previous components with old data and renders this component with new data.
        update_laws(laws): Update laws data and calls new render.
    """

    def __init__(self, parent, law_service, request_data):
        super().__init__(
            parent,
            fg_color="#080b14",
            orientation="vertical",
            width=590,
            height=758,
            corner_radius=0,
        )
        self.parent = parent
        self.laws = []
        self.law_items = []
        self.law_service = law_service
        self.request_data = request_data

        self.error_lbl = None
        self.reload_page_btn = None

        self.pagination = Pagination(self, self.law_service, self.request_data)

        self.render()

    def render(self):
        if self.error_lbl:
            self.error_lbl.destroy()
            self.error_lbl = None
            self.reload_page_btn.destroy()
            self.reload_page_btn = None

        if len(self.laws):
            for item in self.law_items:
                item.destroy()
            self.law_items = []
            self.pagination.destroy()
            for law in self.laws:
                item = LawItem(self, law)
                item.pack(pady=10)
                self.law_items.append(item)
            self.pagination = Pagination(self, self.law_service, self.request_data)
            self.pagination.pack(pady=20)

            # to fix design bug with setting different amount of items (usually at the last page)
            self.update_idletasks()
            self._parent_canvas.configure(scrollregion=self._parent_canvas.bbox("all"))
            # to scroll up after going on the new page
            self._parent_canvas.yview_moveto(0)

        else:
            self.error_lbl = ctk.CTkLabel(
                self,
                text="Something went wrong...",
                text_color="#ff6b6b",
                font=ctk.CTkFont(family="Arial", size=24, weight="bold"),
            )
            self.error_lbl.pack(pady=(100, 20))
            self.reload_page_btn = ctk.CTkButton(
                self,
                fg_color="#697dbc",
                hover_color="#5c70ad",
                text="Reload the page",
                width=70,
                height=50,
                command=lambda: self.parent.request_data(),
            )
            self.reload_page_btn.pack()

    def update_laws(self, laws: List[TLawResponse]):
        self.laws = laws
        self.render()
