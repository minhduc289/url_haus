from load_data import load_file
from quality_check import count_duplicated_url, find_malformed_urls, invalid_datetime
print("=======QualityCheck=======")
print("1. Check Duplicated")
print("2. Check Malformed")
print("3. Check Datetime")
print("4. Exit")
def menu(): 
    user = int(input("Type number command: "))
    if user == 1 : 
        objs = load_file()
        duplicated = count_duplicated_url(objs)
        return duplicated
    if user == 2 : 
        objs = load_file()
        malformed = find_malformed_urls(objs)
        return malformed
    if user == 3 : 
        objs = load_file()
        invalid_url_datetime = invalid_datetime(objs)
        return invalid_url_datetime
    if user == 4 : 
        return "Exit CLI"
print(menu())
     
# Mindset to create CLI : capture user input, int => value error if users type other type
