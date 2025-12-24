from typing import Literal

import customtkinter as ctk

from ...services.laws import LawService


class Pagination(ctk.CTkFrame):
    """
    Pagination UI component to navigate through list of laws.

    Displays:
        - Prev and Next page buttons.
        - Current page button and neighbor page buttons.

    Args:
        parent (ctk.CTkFrame): Reference to parent component.
        law_service (LawService): Using for getting state of pages.
        request_data (DashboardScreen.request_data): Using for request new data and rerender UI.

    Methods:
        render(): Render component.
        go_to_page(page): Go to the {page}.
        _page_btn(page_num): Draw button with {page_num}.
        _prev_or_next_btn(type): Draw prev or next button via {type} .
    """

    def __init__(self, parent, law_service: LawService, request_data):
        super().__init__(
            parent,
            fg_color="transparent",
        )
        self.law_service = law_service
        self.request_data = request_data
        self.total_pages = None
        self.render()

    def _render_page_number_buttons(self):
        total_pages = self.law_service.get_total_pages()
        current_page = self.law_service.current_page

        if total_pages < 6:
            for page_num in range(1, total_pages + 1):
                self._page_btn(page_num)

        else:
            # first page
            self._page_btn(1)

            for idx, page_num in enumerate(range(current_page - 1, current_page + 2)):
                if page_num <= 1 or page_num >= total_pages:
                    continue
                if idx == 0 and page_num >= 3:
                    ctk.CTkLabel(self, text="...").pack(side="left", padx=10)
                self._page_btn(page_num)
                if idx == 2 and page_num <= total_pages - 2:
                    ctk.CTkLabel(self, text="...").pack(side="left", padx=10)

            self._page_btn(total_pages)

    def render(self):
        self.total_pages = self.law_service.get_total_pages()
        print(f"total pages: {self.total_pages}")
        self._prev_or_next_btn(type="prev")
        self._render_page_number_buttons()
        self._prev_or_next_btn(type="next")

    def go_to_page(self, page: int):
        self.law_service.go_to_page(page)
        self.request_data()

    def _page_btn(self, page_num):
        current_page = self.law_service.current_page
        ctk.CTkButton(
            self,
            text=page_num,
            fg_color="#00b262" if current_page == page_num else "#282d3d",
            hover_color="#00b262" if current_page == page_num else "#343a52",
            width=40,
            height=40,
            command=lambda p=page_num: self.go_to_page(p),
        ).pack(
            side="left",
            padx=(5, 5),
        )

    def _prev_or_next_btn(self, type: Literal["prev", "next"]):
        if type not in ["prev", "next"]:
            return
        total_pages = self.law_service.get_total_pages()
        current_page = self.law_service.current_page

        if (current_page != total_pages and type == "next") or (
            current_page != 1 and type == "prev"
        ):
            btn = ctk.CTkButton(
                self,
                text="->" if type == "next" else "<-",
                fg_color="#697dbc",
                hover_color="#5c70ad",
                width=40,
                height=40,
                command=lambda p=current_page: self.go_to_page(
                    p + 1 if type == "next" else p - 1
                ),
            )
            btn.pack(side="left", padx=10)
