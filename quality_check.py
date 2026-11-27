from urllib.parse import urlparse, urlsplit
from datetime import datetime, timezone
from load_data import load_file
#
def find_duplicated_url(records):
    count = {}
    for obj in records: 
        url = obj.url 
        count[url] = count.get(url, 0) + 1 
    duplicated = {}
    for key,value in count.items(): 
        if value > 1 : 
            duplicated[key] = value
    return duplicated
        

def check_malformed_url(url):
    errors = []
    if not isinstance(url, str):
        return ["URL is not a string"]

    if not url.strip():
        return ["URL is empty"]

    if url != url.strip():
        errors.append("URL contains leading or trailing whitespace")

    if any(char.isspace() for char in url):
        errors.append("URL contains whitespace")

    try:
        parsed = urlsplit(url)

        if parsed.scheme not in ("http", "https","ftp"):
            errors.append("Invalid or unsupported URL scheme")

        if not parsed.hostname:
            errors.append("Missing hostname")

        # Accessing port can raise ValueError
        if parsed.port is not None:
            if not 1 <= parsed.port <= 65535:
                errors.append("Invalid port number")

    except ValueError:
        errors.append("URL contains invalid structure")

    return errors
def summarize_malformed_urls(records): 
# If check URL based on the above function check, this function doens't catch the URL not string and empty because 
#error = []
    total_malformed = 0 
    for record in records : 
        error = check_malformed_url(record)
        if error: 
            total_malformed += 1 
    return {"total_malformed": total_malformed}
def find_malformed_urls(records):
    malformed = []

    for obj in records:
        error = check_malformed_url(obj.url)
        if error:
            malformed.append({
                "id": obj.id,
                "url": obj.url,
                "errors": error
            })

    return malformed

def check_datetime(record):
    # 1. Check for None FIRST before calling .strip()
    if record.dateadded is None or not str(record.dateadded).strip():
        return ["Timestamp is missing"]

    date_str = record.dateadded.replace("UTC", "").strip()

    # 2. Parse the datetime (do NOT return early here)
    try:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return ["Invalid format or Invalid date"]

    # 3. Check if the valid timestamp is in the future
    now = datetime.now(timezone.utc)
    aware_datetime = date_obj.replace(tzinfo=timezone.utc)
    if aware_datetime > now:
        return ["Timestamp is in the future"]

    # 4. Return valid only after passing all checks
    return []
def find_invalid_datetime(list_objs):
    invalid_obj = []
    for obj in list_objs:  
        error = check_datetime(obj)
        if error : 
            invalid_obj.append({
                "id": obj.id,
                "dateadded": obj.dateadded,
                "error" : error
            }) 
    return invalid_obj 
# inconsistent dict keys (errors vs error)
# Order of checks in check_malformerd_url 
