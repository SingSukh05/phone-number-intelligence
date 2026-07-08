from pathlib import Path
import sqlite3 # in extensions in VScode on the right search for vscode-sqlite and install it

DBPath=str(Path(__file__).with_name('phonenumberinfo.sqlite'))  #must be in same directory as the python file
conn = sqlite3.connect(DBPath)
cursor = conn.cursor()
cursor.execute('select id, PhoneNumber, FullName from CustomerList;') #SQL query

#Different menthods to deal with the database data are presented using multiple lists or a dictionary
phone_numbers=[]
customer_names=[]

customer_info_setkey={}

for row in cursor.fetchall():
#   put each data piece in its own list
    phone_numbers.append(row[1])
    customer_names.append(row[2])

#   put all the data into a dictionary, set key to the id value from the database
    customer_info_setkey.setdefault(row[0],[]).append(row[1])
    customer_info_setkey.setdefault(row[0],[]).append(row[2])

# close curser and database connection
cursor.close()
del cursor
conn.close()

print (f"Show first 5 phone numbers {phone_numbers[:5]}")
print (f"Show first 5 customers {customer_names[:5]}")

x=1
stroutput=''
for i in customer_info_setkey:
    if stroutput != '': stroutput = stroutput + ', ' 
    #You pull the entire data set if you dont specify a position   
    stroutput = stroutput + str(i) + ', ' +str(customer_info_setkey[i])
    x+=1
    if x > 5: break
print (f"Show first 5 customers full info - id is key from database table {stroutput}")

del phone_numbers[0]
del customer_names[0]
del customer_info_setkey[1]
print ('\nDelete 1 customer from phone phone_numbers and customer_names - delete 1 customer from customer_info_setkey')
print (f"Show first 5 phone numbers {phone_numbers[:5]}")
print (f"Show first 5 customers {customer_names[:5]}")

x=1
stroutput=''
for i in customer_info_setkey:
    if stroutput != '': stroutput = stroutput + ', '    
    #You can pull each data piece by referencing its position
    stroutput = stroutput + str(i) + ', ' + str(customer_info_setkey[i][0]) + ', ' + str(customer_info_setkey[i][1])
    x+=1
    if x > 5: break
print (f"Show first 5 customers full info - id is key from database table {stroutput}")

