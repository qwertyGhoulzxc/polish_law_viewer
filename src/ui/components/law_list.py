from typing import List

import customtkinter as ctk

from ...services.types import TLawResponse
from .law_item import LawItem


class LawList(ctk.CTkScrollableFrame):
    def __init__(self, parent):
        super().__init__(
            parent,
            fg_color="transparent",
            orientation="vertical",
            width=590,
            height=758,
        )
        self.laws = []
        self.law_items = []
        self.render()

    def render(self):
        for item in self.law_items:
            item.destroy()
        self.law_items = []
        for law in self.laws:
            item = LawItem(self, law)
            item.pack(pady=10)
            self.law_items.append(item)

    def update_laws(self, laws: List[TLawResponse]):
        self.laws = laws
        self.render()
