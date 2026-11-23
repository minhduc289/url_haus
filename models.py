import json
from dataclasses import dataclass
from typing import Optional
from urllib.parse import urlparse
from collections import Counter
@dataclass 
class ThreatRecord: 
    id : int 
    url: str 
    url_status : str
    url_link : str
    threat : str
    tags : list 
    reporter: str
    dateadded : str
    last_online : Optional[str] = None
    def __post_init__(self):
        # Automatically parse the URL string into components upon creation
        self._parsed_url = urlparse(self.url)

    @property
    def scheme(self) -> str:
        return self._parsed_url.scheme

    @property
    def hostname(self) -> str:
        # urlparse might return None if the URL is malformed, so we return an empty string safely
        return self._parsed_url.hostname or ""

    @property
    def path(self) -> str:
        return self._parsed_url.path