from load_data import load_file
from quality_check import count_duplicated_url, find_malformed_urls, invalid_datetime
from summarize import generate_local_report 
def menu(): 
    print("====================")
    print("1. Quality Check ")
    print("2. Summary ")
    print("3. Exit")
    print("====================")
    
menu()