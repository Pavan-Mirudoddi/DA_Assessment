#SECTION – 1 Python Programming and File HandlingSECTION – 1 Python Programming and File Hand
#PART – A : File Handling
import pandas as pd
import re


df=pd.read_csv(r"C:\Users\Pawan\Downloads\library_records.txt")
print(df)
#Requirements
#Read all lines from the file
print(df)
#Print each line
for i in range(len(df)):
    print(df.iloc[i])
#Display the total number of lines present in the file
print("Total number of lines:", len(df))



#Task A-2: Print Section Headers

#Extract only the lines that represent section names
#section_headers = df[df['SECTION 1:'].notnull()]['SECTION 1:'].unique()

#Display them as a numbered list
#print("Section Headers:", section_headers)
#for i, header in enumerate(section_headers, start=1):
 #    print(f"{i}. {header}")


#PART – B : Regex Pattern Extraction
#Task B-1: Extract Email Addresses
#Extract all email addresses available in the file.
for i in range(len(df)):
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    email_addresses = re.findall(email_pattern, df.to_string())
    print("Email Addresses:")
    for email in email_addresses:
        print(email)
print("----------------------------------------------------------------------------")
#Print only unique email addresses
unique_email_addresses = set(email_addresses)
print("Unique Email Addresses:")
for email in unique_email_addresses:
    print(email)
#Support different email formats
email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
email_addresses = re.findall(email_pattern, df.to_string())
print("Email Addresses:")
for email in email_addresses:
    print(email)
#Task B-2: Extract Phone Numbers

#Identify all phone numbers from the records.
#Extract phone numbers
phone_pattern = r'\b\d{10}\b'
phone_numbers = re.findall(phone_pattern, df.to_string())
print("Phone Numbers:")
for phone in phone_numbers:
    print(phone)    
print("----------------------------------------------------------------------------")
#Display corresponding names along with phone numbers
name_pattern = r'Name:\s*([A-Za-z\s]+)'
names = re.findall(name_pattern, df.to_string())
print("Names and Phone Numbers:")
for name, phone in zip(names, phone_numbers):
    print(f"{name}: {phone}")

#Task B-3: Extract Dates
#Extract dates in YYYY-MM-DD format
date_pattern = r'\b\d{4}-\d{2}-\d{2}\b'
dates = re.findall(date_pattern, df.to_string())
print("Dates in YYYY-MM-DD format:")
for date in dates:
    print(date)
print("----------------------------------------------------------------------------")
#Print all unique dates
unique_dates = set(dates)
print("Unique Dates:")
for date in unique_dates:
    print(date)
#Identify:Oldest date,Most recent date
if dates:
    oldest_date = min(dates)
    most_recent_date = max(dates)
    print(f"Oldest Date: {oldest_date}")
    print(f"Most Recent Date: {most_recent_date}")
#PART – C : Searching & Sorting
#Task C-1: Search Member by Name
#Search for a member using their name.
#Accept a member name as input

#Display complete member details if found
#Otherwise display a “Not Found” message
member_name = input("Enter member name to search: ")
member_details = df[df['Name'].str.contains(member_name, case=False, na=False)]
if not member_details.empty:
    print("Member Details:")
    print(member_details)
else:
    print("Not Found")

    
 
    



    





    
    


