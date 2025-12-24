import os
import platform
import textwrap
from datetime import datetime

import customtkinter as ctk

from ...services.laws import LawService
from ...services.types import TLawResponse
from ...utils.write_law import get_path


class LawItem(ctk.CTkFrame):
    """
    Law Item UI component for representing main information about the law.

    Displays:
        - Text title of the law.
        - Text is that law now active.
        - Text date of publication this law.

    Args:
        parent (ctk.CTkFrame): Reference to parent component.
        law (TLawResponse): Law data dict.

    Methods:
        _make_all_items_clickable(func): Function that apply handler {func} to the all children.
        open_pdf(): Button click handler. Open PDF file in default application of your's OS system.
    """  # noqa: E501

    def __init__(self, parent, law: TLawResponse):
        super().__init__(
            parent,
            width=550,
            height=130,
            fg_color="#282d3d",
        )
        self.law = law
        self.pack_propagate(False)
        # Title
        self.display_title = textwrap.shorten(
            self.law["title"], width=170, placeholder="..."
        )
        self.title_lbl = ctk.CTkLabel(
            self,
            text=self.display_title + "\n",
            font=("Arial", 16),
            fg_color="transparent",
            text_color="#e9f0f5",
            wraplength=520,
            justify="left",
        )
        self.title_lbl.pack(pady=15, padx=15, side="left")

        # Is active status
        self.is_active_lbl = ctk.CTkLabel(
            self,
            text="Aktywny\n" if self.law["status"] else "Nieaktywny\n",
            fg_color="transparent",
            text_color="#00b262" if law["status"] else "#ff1648",
            font=("Arial", 16),
        )
        self.is_active_lbl.place(relx=1.0, rely=1.0, anchor="se", x=-5, y=-16)

        # Announcement date
        self.date_obj = datetime.strptime(self.law["announcementDate"], "%Y-%m-%d")
        self.announcement_date_lbl = ctk.CTkLabel(
            self,
            text=f"{self.date_obj.strftime('%d-%m-%Y')}",
            fg_color="transparent",
            text_color="#e9f0f5",
            font=("Arial", 16),
        )

        self.announcement_date_lbl.place(relx=1.0, rely=1.0, anchor="se", x=-5, y=-5)

        # Binding action
        self._make_all_items_clickable(self.open_pdf)

    def _make_all_items_clickable(self, func):
        self.configure(cursor="hand2")
        self.bind("<Button-1>", command=func)
        for child in self.winfo_children():
            try:
                child.configure(cursor="hand2")
            except:
                pass
            child.bind("<Button-1>", command=func)

    def open_pdf(self, event=None):
        path = get_path(self.law["id"])

        LawService.download_law(self.law)
        if platform.system() == "Darwin":
            os.system(f'open "{path}"')
        elif platform.system() == "Windows":
            os.startfile(path)
        else:
            os.system(f'xdg-open "{path}"')
