from load_data import load_file
objs = load_file()
def filter_by_date(date: str):
    for obj in objs:
        dateadded = obj.dateadded
        if not dateadded: 
            continue
def filter_by_status(status: str): 
    pass 
def filter_by_threatName(threatName: str): 
    pass 
def filter_by_tagName(tagName: str): 
    pass 
def filter_by_reporterName(reporterName: str): 
    pass
     