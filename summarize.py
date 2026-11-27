from datetime import date
def count_frequency(items: list) -> dict[str,int]: 
    counts : dict[str,int] = {}
    for item in items: 
        counts[item] = counts.get(item, 0) + 1 
    return counts

def most_frequent(count_obj: dict[str, int],n: int| None = 10) -> list[tuple[str,int]]:
    # this functions return the n frequent items
    ordered_count = sorted(count_obj.items(), key = lambda item: item[1], reverse = True)
    if n is None : 
        return ordered_count
    if n <= 0: 
        return []
    return ordered_count[:n] 
def extract_day(records: list) -> dict: 
    for record in records:  
        record_datetime = record.dateadded
        if record_datetime is None or not record_datetime.strip(): 
            continue    
        if record_datetime:     
            obj_date, obj_time_utc = record_datetime.strip().split(" ")
        a = count_frequency(obj_date)
    return a   
    
def normalize_value(value: object, default: str | None = "unknown") -> str | None:
    if value is None:
        return default
    cleaned = str(value).strip().lower()
    return cleaned if cleaned else default

def generate_local_report(records: list) ->dict:
    status_counts = count_frequency(record.url_status for record in records)
    scheme_counts = count_frequency(record.scheme for record in records)
    hostname_counts = count_frequency(record.hostname for record in records)
    reporter_counts = count_frequency(record.reporter for record in records)
    threat_counts = count_frequency(record.threat for record in records)
    all_tags= []
    for record in records:  
        tags = record.tags # there are some tags is None ==> None type object is not iterable
        if tags : 
            for tag in tags: 
                all_tags.append(tag)        
    tag_counts = count_frequency(all_tags)
        
    return {"total": len(records),
            "status_counts": most_frequent(status_counts,2),
            "threat_counts": most_frequent(threat_counts,2),
            "scheme_counts": most_frequent(scheme_counts,2), 
            "hostname_counts": most_frequent(hostname_counts,2), 
            "reporter_counts": most_frequent(reporter_counts,2), 
            "tag_counts": most_frequent(tag_counts,2)}
#When I add count_frequency in insde the most_frequent function, it results in what if I don't need count frequency. 

