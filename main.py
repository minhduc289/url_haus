from load_data import load_file
from quality_check import find_duplicated_url, find_malformed_urls, check_datetime
def menu():
    #a = load_file("dataset.json")
    while True:
        print("=======MENU=======")
        print("1. Summarize")
        print("2. Filter")
        print("3. Check Quailty")
        print("4. Exit")
        user = int(input("Type number command: ")) # có nên để int ở đây không
        if not user.strip(): 
            return "Missing value"
        if user < 1 or user > 4 : 
            return "Menu only from 1-4"
        if ValueError: 
            return "Wrong format. Typing only 1-4"
        
        
def execute_function(user): 
    objs= load_file()
    try : 
        if user == 1 : 
            duplicated = find_duplicated_url(objs)
            return duplicated
        if user == 2 : 
            malformed = find_malformed_urls(objs)
            return malformed
        if user == 3 :
            invalid_url_datetime = check_datetime(objs)
            return invalid_url_datetime
        if user == 4 : 
            return []
    except ValueError: 
        print("Only number 1-4")
# Mindset to create CLI : capture user input, int => value error if users type other type
# The menu doesn't work if find_duplicate and find_malformed return None when they don't find any problem
if __name__ == "__main__": 
    menu()

'''Mình muốn nó như thế nào 
- Hiện tại mình có các chức năng là local_filtering, summarize, check_quality 
- Với local_filtering thì mình mong muốn là người dùng không phải manually 
gọi hàm truyền tham số mà chỉ cần cho tên tag
'''