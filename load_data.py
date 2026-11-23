import json
from models import ThreatRecord
def load_file(): 
    with open("dataset.json") as file :
        data = json.load(file)
    list_records = []
    for id, records in data.items() : 
        for record in records: 
            record["id"] = id
            list_records.append(record)
    list_objects = []
    for record in list_records: 
        a = ThreatRecord(id = record["id"], url = record["url"], url_status = record["url_status"], url_link= record["urlhaus_link"],
                        threat = record["threat"], tags = record["tags"], reporter = record["reporter"],
                        dateadded= record["dateadded"], last_online=record.get("last_online"))
        list_objects.append(a)
    return list_objects

#use .get() for potential missing fields
# id is not int, in JSON it's almost string


            