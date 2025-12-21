from typing import Optional, TypedDict


class TLawResponse(TypedDict):
    title: str
    status: bool
    announcementDate: str
    pathToPdf: Optional[str]
