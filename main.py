from load_data import load_file
from datetime import date
from local_filtering import filter_records
from summarize import generate_local_report
from quality_check import find_duplicated_url, find_malformed_urls, check_datetime
def menu():
    records = load_file("dataset.json")
    while True:
        print("=======MENU=======")
        print("1. Summarize")
        print("2. Filter")
        print("3. Check Quailty")
        print("4. Exit")
        user = input("Type number command: ").strip() # có nên để int ở đây không
        if user not in ["1","2","3","4"] : 
            print("====WRONG TYPE - Only 1-4====")
            continue
        if user == "4" :
            print("=======Exit=======") 
            break
        if user == "1": 
            print(generate_local_report(records))
        if user == "2":
            tag = ask_tag(records)
            status = ask_status()
            hostname = ask_hostname()
            date_from = ask_date()
            date_to = ask_date()
            print(filter_records(records, tag, status, hostname, date_from, date_to))
        if user == "3":
            pass 
def ask_tag(records): 
    all_tags = set()
    for record in records: 
        tags = record.tags
        if not tags : 
            continue
        for tag in tags : 
            clean_tag = tag.strip().lower()
            all_tags.add(clean_tag)
    while True: 
        user_tag = input("TagName or Enter to pass: ").strip()
        if not user_tag: 
            return None
        if user_tag not in all_tags: 
            print("TagName not in data")
            continue 
        return user_tag
def ask_hostname(): 
#Chưa hoàn thiện phần này
    while True: 
        user_hostname = input("Hostname or Enter to pass: ")
        if not user_hostname: 
            return None
def ask_date(): 
    while True: 
        user_date = input("Date[YYYY-MM-DD] or Enter to pass: ").strip()
        if not user_date : 
            return None 
        try : 
            convert_to_datetype = date.strptime(user_date, "%Y-%m-%d")
            return convert_to_datetype
        except ValueError: 
            print("Ngày không hợp lệ")
def ask_status():
    while True: 
        user_status = input("Status[online/offline] or Enter to pass: ").strip()
        if not user_status : 
            return None 
        clear_status = user_status.lower()
        if clear_status in ["online","offline"]: 
            return clear_status 
        print("Only online/offline")

    
# Mindset to create CLI : capture user input, int => value error if users type other type
# The menu doesn't work if find_duplicate and find_malformed return None when they don't find any problem
if __name__ == "__main__": 
    menu()
    