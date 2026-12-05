from load_data import load_file
from datetime import date
def filter_by_tag (records, tag = None) -> list: 
# It works but the output is hard to read
    list_tag = []
    if not tag : 
        return records
    for record in records : 
        if not record.tags: 
            continue
        else : 
            if tag in record.tags: 
                list_tag.append(record)
    return list_tag
def filter_by_status (records, status = None) -> list: 
    if not status : 
        return records
    list_status = []
    for record in records : 
        if record.url_status: 
            if record.url_status == status : 
# an empty list is equal to not record tag 
                list_status.append(record)
    return list_status
def filter_by_date(records, date_from = None, date_to = None ):
# Users have to write the parameters in date_type    
    list_records = []
    if not date_from and not date_to : 
        return records
# các trường hợp edge case là nếu date_from > date_to thì sao, khoảng thời gian out of range, hai khoảng thời gian bằng nhau
    for record in records :
        if not record.date : 
            continue
        if date_from and date_to : 
             if date_from <= record.date <= date_to:
                 list_records.append(record)
        if date_from and not date_to: 
            if record.date >= date_from:
                list_records.append(record)
        if date_to and not date_from: 
            if record.date <= date_to:
                list_records.append(record)
    return list_records
def filter_by_hostname(records, hostname = None):
# chưa xử lí được edge cases ở hàm này    
    if not hostname : 
        return records 
    list_record = []
    for record in records : 
        if not record.hostname: 
            continue 
        if record.hostname == hostname or record.hostname.endswith(hostname): 
            list_record.append(record)
    return list_record
def filter_records(records, tag=None, status=None, hostname = None, date_from = None, date_to = None):
    result = filter_by_tag(records, tag)
    result = filter_by_status(result, status)
    result = filter_by_hostname(result, hostname)
    result = filter_by_date(result, date_from, date_to)
    return result
a = load_file("dataset.json")
print(filter_by_hostname(a,"10"))
'''
Need to fix : 
Output : the program prints the list of objects ==> Hard to read
Filter_by_date : users have to manually right date_type 
More advanced : CLI users choose which tasks
'''
