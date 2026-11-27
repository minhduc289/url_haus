from load_data import load_file
from quality_check import find_duplicated_url, find_malformed_urls, check_datetime
def menu():
    while True:
        print("=======QualityCheck=======")
        print("1. Check Duplicated")
        print("2. Check Malformed")
        print("3. Check Datetime")
        print("4. Exit")
        user = int(input("Type number command: "))
        result = execute_function(user)
        if not result : 
            break 
        print(result)
        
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