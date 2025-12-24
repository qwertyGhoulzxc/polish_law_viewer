from typing import Optional, TypedDict


class TLawResponse(TypedDict):
    id: str
    title: str
    status: bool
    announcementDate: str
    pathToPdf: Optional[str]
