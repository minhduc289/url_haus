from load_data import load_file
from datetime import datetime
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
            return generate_local_report(records)
        if user == "2":
            tag = ask_text()
            status = ask_status()
            hostname_suffix = ask_text()
            date_from = ask_date()
            date_to = ask_date()
            return filter_records(records, tag, status, hostname_suffix, date_from, date_to)
        if user == "3":
            pass 
def ask_text(): 
    while True: 
        user = input("Tag/Hostname or Enter to pass ").strip()
        if not user : 
            return None 
        else : 
            return user
def ask_date(): 
    while True: 
        user_date = input("Date[YYYY-MM-DD] or Enter to pass: ").strip()
        if not user_date : 
            return None 
        try : 
            convert_to_datetype = datetime.strptime(user_date, "%Y-%m-%d")
            return convert_to_datetype
        except ValueError: 
            print("Ngày không hợp lệ")
def ask_status():
    while True: 
        status = input("Status[online/offline] or Enter to pass: ").strip()
        if not status : 
            return None 
        clear_status = status.lower()
        if clear_status in ["online","offline"]: 
            return clear_status 
        print("Only online/offline")

    
# Mindset to create CLI : capture user input, int => value error if users type other type
# The menu doesn't work if find_duplicate and find_malformed return None when they don't find any problem
if __name__ == "__main__": 
    menu()
'''Mình muốn nó như thế nào 
- Hiện tại mình có các chức năng là local_filtering, summarize, check_quality 
- Với local_filtering thì mình mong muốn là người dùng không phải manually 
gọi hàm truyền tham số mà chỉ cần cho tên tag
'''