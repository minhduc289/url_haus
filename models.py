from dataclasses import dataclass
from typing import Optional
from urllib.parse import urlparse
from datetime import datetime
@dataclass 
class ThreatRecord: 
    id : str 
    url: str 
    url_status : str
    url_link : str
    threat : str
    tags : Optional[list]
    reporter: str
    dateadded : str
    last_online : Optional[str] = None
    def __post_init__(self):
        # Automatically parse the URL string into components upon creation 
        self._parsed_url = urlparse(self.url)
    
    #Tại sao không viết thẳng vô luôn mà phải viết vô property self._parsed_url.scheme = scheme
    #Sự khác nhau giữa hai phương thức
    
        if not self.dateadded : 
            self._added_at = None
        else:
            try : 
                self._added_at = datetime.strptime(self.dateadded, "%Y-%m-%d %H:%M:%S UTC")
                self.date = self._added_at.date()
                self.time = self._added_at.time() 
            except (ValueError,TypeError): 
                self._added_at = None
                self.date = None
                self.time = None
                
    #urlparse sẽ raise error khi, hiện tại không có url nào raise error cả 
# sử dụng '''''' để làm chú thích làm ảnh hưởng tới code           
        # what if urlparse raise Errors => the program crashes

    @property
    def scheme(self) -> str:
        return self._parsed_url.scheme
    
    #property : hiểu đơn giản chức năng của nó sẽ biến một method 
    #thành một attributes thay vì phải goi self.scheme() thì dùng property 
    #chỉ cần self.scheme
    @property
    def hostname(self) -> str:
        # urlparse might return None if the URL is malformed, so we return an empty string safely
        # CHỗ này có "" vì nếu scheme không có thì urlparse sẽ turn về "" chứ không phải None
        return self._parsed_url.hostname or ""

    @property
    def path(self) -> str:
        return self._parsed_url.path
    
# I have to parse datetime to obj.date = date obj.time = time 
# How can I do this ? 