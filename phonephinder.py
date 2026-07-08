import re

def clean_phone_numbers(numbers, customers):
    clean_numbers = []
    customerName = []
    for index, num in enumerate(numbers):
        cleaned_data = re.sub(r'\D', '', num)
        
        if len(cleaned_data) != 10:
            continue
        if re.search(r"^[01]", cleaned_data[:1]):
            continue
        if re.search(r"^[01]", cleaned_data[3:4]):
            continue
        if re.search(r"^5{3}", cleaned_data[3:6]):
            continue
    
        clean_numbers.append(cleaned_data)
        customerName.append(customers[index])
        
    return clean_numbers, customerName

def find_number(numbers, cus, search_term):
    # TODO: Create a function that accepts a list and a search term and returns information about whether or not the search_term appears in the list
    # This function searches for an entire US phone number

    matches = []
    
    for index, num in enumerate(numbers):
        if num == search_term:
            matches.append((num, cus[index]))
    
    count = len(matches)
    if count > 0:
        result = f"The phone number was found {count} time in the list of phone numbers: {matches}"
    else:
        result = f"The phone number {search_term} was not found in the list of phone numbers."

    return result

def find_areacode(numbers, cus, search_term):
    # TODO: Create a function that accepts a list and a search term and returns information about whether or not the search_term appears in the list
    # This function searches for the area code of a phone number
    
    matches = []
    
    for index, num in enumerate(numbers):
        if num[:3] == search_term:
            matches.append((num, cus[index]))
    
    count = len(matches)
    if count > 0:
        result = f"The phone number was found {count} time in the list of phone numbers: {matches}"
    else:
        result = f"The phone number {search_term} was not found in the list of phone numbers."
    return result
        
        

    
def find_exchange(numbers, cus, search_term):
    # TODO: Create a function that accepts a list and a search term and returns information about whether or not the search_term appears in the list
    # This function searches for the exchange of a phone number
    
    
    matches = []
    
    for index, num in enumerate(numbers):
        if num[3:6] == search_term:
            matches.append((num, cus[index]))
    
    count = len(matches)
    if count > 0:
        result = f"The phone number was found {count} time in the list of phone numbers: {matches}"
    else:
        result = f"The phone number {search_term} was not found in the list of phone numbers."
    return result


def FindName(numbers, cus, search_term):
    
    matches = []
    
    for index, customer in enumerate(cus):
        if customer.upper() in search_term.upper():
            matches.append((numbers[index], cus ))

    count = len(matches)
    if count > 0:
        result = (f"The name was found {count} time in the list of customers {matches}")
    else:
        result = f"The name {search_term} was not found in the list of customers."
    
    return result
    
            
        
   