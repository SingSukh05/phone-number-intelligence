import phonephinder
import csv
import sqlite3
from pathlib import Path

def SqlRead(filename:str):
  
  DBPath = str(Path(__file__).with_name('phonenumberinfo.sqlite'))
  conn = sqlite3.connect(DBPath)
  cursor = conn.cursor()
  cursor.execute('select id, PhoneNumber, FullName from CustomerList;') #SQL query

  #Different menthods to deal with the database data are presented using multiple lists or a dictionary
  phone_numbers=[]
  customer_names=[]

  customer_info_setkey={}

  for row in cursor.fetchall():
  # put each data piece in its own list
    phone_numbers.append(row[1])
    customer_names.append(row[2])
  

  
  # close curser and database connection
  cursor.close()
  del cursor
  conn.close()
  
  return phone_numbers, customer_names



def present_menu():
  
  while True:
    print("Please choose from the following options:")
    print("(F) Search for full phone number")
    print("(A) Search for area code")
    print("(E) Search for exchange")
    print("(X) Exit the program")
    print("(C) Search for Customer")

    selection = input("Enter your selection: ").upper().strip()

    if selection in ['F', 'A', 'E', 'X', 'C']:
      return selection
    else:
      
      print("Wrongggg!!!!!")
      
   
def main():
  
  
  phone_numbers, customer_names = SqlRead('phonenumberinfo.sqlite')
  
  print(' ')
  print(f"Total Nums in original list: {len(phone_numbers)}")

  clean_num_list, clean_customer = phonephinder.clean_phone_numbers(phone_numbers, customer_names)
 
  print(f"Valid Customer {len(clean_customer)}")
  print(f"Total Valid Nums: {len(clean_num_list)}")
  print(' ')
  print (f"Sample Nums {clean_num_list[:5]}")
  print (f"Sample Customer{customer_names[:5]}")
  print(' ')


  while True:
    user_choice = present_menu()
    if user_choice == 'X':
      print(' ')
      print("BYEEEEEEE")
      break
    else:
     
      print(' ')
      if user_choice == 'F':
        search_term = input("Search for # : ")
        result = phonephinder.find_number(clean_num_list, clean_customer , search_term)
        print(result)
      elif user_choice == 'A':
        search_term = input("Search for # : ")
        result = phonephinder.find_areacode(clean_num_list, clean_customer , search_term)
        print(result)
      elif user_choice == 'E':
        search_term = input("Search for # : ")
        result = phonephinder.find_exchange(clean_num_list, clean_customer , search_term)
        print(result)
      elif user_choice == 'C':
        search_name = input("Search for name: ")
        SearchCustomerName = phonephinder.FindName(clean_num_list, clean_customer , search_name)
        print(SearchCustomerName)
        print(' ')
      


if __name__== "__main__":
  main()

#8274237729
#Grayson Boyer