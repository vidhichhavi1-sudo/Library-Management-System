# -*- coding: utf-8 -*-
"""
Created on Sat Jun  7 06:41:16 2025

@author: SYS-21
"""

import pandas as pd
pd.set_option("display.max_columns",None)
pd.set_option("display.width",None)
import numpy as np
import matplotlib.pyplot as plt
import os

# Create file if it doesn't exist
if not os.path.exists("Library.csv"):
    df = pd.DataFrame(columns=["Book ID", "Title", "Author", "Year", "Quantity"])
    df.to_csv("Library.csv", index=False)

def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Title: ")
    author = input("Enter Author: ")
    year = input("Enter Year: ")
    quantity = input("Enter Quantity: ")
   

    df = pd.read_csv("Library.csv")
    df.loc[len(df)] = [book_id, title, author, year, quantity]
    df.to_csv("Library.csv", index=False)
    print(" Book added successfully!\n")

def display_books():
    df = pd.read_csv("Library.csv")
    print("\n All Books:")
    print(df)

def search_book():
    title = input("Enter title to search: ")
    df = pd.read_csv("Library.csv")
    result = df[df["Title"].str.contains(title, case=False)]
    if result.empty:
        print(" Book not found.")
    else:
        print(" Search Result:")
        print(result)

def update_quantity():
    book_id = input("Enter Book ID to update: ")
    new_qty = input("Enter new quantity: ")
    df = pd.read_csv("Library.csv")
    if book_id in df["Book ID"].astype(str).values:
        df.loc[df["Book ID"].astype(str) == book_id, "Quantity"] = new_qty
        df.to_csv("Library.csv", index=False)
        print(" Quantity updated.\n")
    else:
        print(" Book ID not found.\n")

def delete_book():
    book_id = input("Enter Book ID to delete: ")
    df = pd.read_csv("Library.csv")
    if book_id in df["Book ID"].astype(str).values:
        df = df[df["Book ID"].astype(str) != book_id]
        df.to_csv("library.csv", index=False)
        print(" Book deleted.\n")
    else:
        print("Book ID not found.\n")
        
def addNewMember():
    mid=int(input('Enter a member id:'))
    m_name=input('Enter member name:')
    phoneno=int(input("Enter phone number"))
    numberofbooksissued=0
    mdf=pd.read_csv('Membersofliberary.csv')
    n=mdf['mid'].count()
    mdf.at[n]=[mid,m_name,phoneno,numberofbooksissued]
    mdf.to_csv("Membersofliberary.csv",index=False)
    print('New member added successfully')
    print(mdf)
    
    
def searchMember():
    mname=input('Enter a  member name:')
    bdf=pd.read_csv('Membersofliberary.csv')
    df=bdf.loc[bdf['mname']==mname]
    if df.empty:
        print('no member found with the given name')
    else:
         print('Members details are:')
         print(df)
         
def deleteMember():
    mid=float(input('Enter a member id'))
    bdf=pd.read_csv('Membersofliberary.csv')
    bdf=bdf.drop(bdf[bdf["mid"]==mid].index)
    bdf.to_csv("Membersofliberary.csv",index=False)
    bdf=pd.read_csv('Membersofliberary.csv')
    bdf=bdf.drop(bdf[bdf['mid']==mid].index)
    bdf.to_csv('"Membersofliberary.csv",index=False')
    print('member deleted successfully')
    print(bdf)
    
def showMembers():
    bdf=pd.read_csv('Membersofliberary.csv')
    print(bdf)
    
def issueBooks():
    book_name=input("Enter book title:")
    bdf=pd.read_csv('Library.csv')
    bdf=bdf.loc[bdf['Title']==book_name]
    if bdf.empty:
        print('no books found in the library')
        return
    m_name=input("Enter member name: ")
    mdf=pd.read_csv("Membersofliberary.csv")
    mdf=mdf.loc[mdf["m_name"]==m_name]
    if mdf.empty:
        print("No Such Member found")
        return
    dateofissue=input("Enter date of issue:")
    numberofbooksissues=int(input("Enter number of book issue:"))
    bdf=pd.read_csv("BOOKissuedbyMEMBERS.csv")
    n=bdf["book_name"].count()
    bdf.loc[n]=[book_name,m_name,dateofissue,numberofbooksissues,""]
    bdf.to_csv("BOOKissuedbyMEMBERS.csv", index=False)
    print("Book issued successfully")
    print(bdf) 
    
def show_graph():
    df = pd.read_csv("Library.csv")
    plt.bar(df["Book ID"], df["Quantity"].astype(int), color='skyblue')
    plt.xlabel("Book ID")
    plt.ylabel("Quantity")
    plt.title("Book Quantities in Library")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
def ShowBooks():
    bdf=pd.read_csv("Library.csv")
    print(bdf)
    
    
def searchmember():
    mname=input("Enter a member name :")
    bdf=pd.read_csv("Membersofliberary.csv")
    df=bdf.loc[bdf["m_name"]==mname]
    if df.empty:
        print('No member found with given name')
    else:
        print('member details are:')
        print(df)
        
def addNewMember():
    mid=int(input("Enter a member ID:"))
    mname=input("enter member name:")
    phoneno=int(input("enter phone number:"))
    numberofbooksissued=0
    mdf=pd.read_csv("Membersofliberary.csv")
    n=mdf["mid"].count()
    mdf.loc[n]=[mid,mname, phoneno, numberofbooksissued]
    mdf.to_csv("Membersofliberary.csv",index=False)
    print("New member added successfully")
    print(mdf)
    
def deleteMember():
    mid=float(input("Enter a member  id:"))
    bdf=pd.read_csv('Membersofliberary.csv')
    bdf=bdf.drop(bdf[bdf["mid"]==mid].index)
    bdf.to_csv("Membersofliberary.csv",index=False)
    print("Member deleted successfully")
    print(bdf)
    
def returnBook():
    m_name=input("Enter a member name:")
    book_name=input("Enter book name:")
    idf=pd.read_csv("BOOKissuedbyMEMBERS.csv")
    idf=idf.loc[idf["book_name"]==book_name]
    if idf.empty:
        print("The book is not issued to the member")
    else:
        print("Book can be returned")
        ans=input("Are you sure you want to return the book:")
        if ans.lower()=="yes":
            idf=pd.read_csv("BOOKissuedbyMEMBERS.csv")
            idf=idf.drop(idf[idf["book_name"]==book_name].index)
            idf.to_csv("BOOKissuedbyMEMBERS.csv",index=False)
            print("Book returned successfully")
        else:
            print("Return operation cancelled")

def showissuebooks():
    idf=pd.read_csv("BOOKissuedbyMEMBERS.csv")
    print(idf)
    
    
def deleteissuedBooks():
    book_name=input("Enter a book name:")
    bdf=pd.read_csv("BOOKissuedbyMEMBERS.csv")
    bdf=bdf.drop(bdf[bdf["book_name"]==book_name].index)
    bdf.to_csv(".csv",index=False)
    print("Deleted Issued Books Successfully")
    print(bdf)
    
def showCharts():
    print("Press 1 - Books and their Quantity")
    print("Press 2 - Number of Books issued by members ")
    ch=int(input("Enter your choice:"))
    if ch==1:
         df= pd.read_csv("Library.csv")
         df= df[["Title","Quantity"]]
         df.plot(kind="bar" , color="red")
         plt.xlabel("title------->")
         plt.ylabel("quantity-------->")
         plt.show()
    if ch==2:
         df=pd.read_csv("BOOKissuedbyMEMBERS.csv")
         df= df[["m_name" , "numberofbooksissues"]]
         df.plot(kind="bar",color="red")
         plt.xlabel("Member name------->")
         plt.ylabel("number of books issued-------->")
         plt.show()
         
def login():
    uname=input("Enter Username:")
    pwd=input("Enter Password:")
    df=pd.read_csv("users")
    df= df.locdf("username")==uname
    if df.empty:
        print("Invalid Username given")
        return False
    else:
        df=df.loc[df["password"]==pwd]
        if df.empty:
            print("Invalid Password")
            return False
        else:
            print("Username and Password matched successfully")
            return True
         
                      
    
    ###############################

da={'book id':['B001','B002','B003','B004','B005','B006','B007','B008','B009','B010','B011','B012','B013','B014','B015','B016','B017','B018','B019','B020'],'QUANTITY':[90,80,100,99,110,200,200,200,200,200,200,200,200,150,180,89,70,190,80,80]}
dp=pd.DataFrame(da)
dp.plot(kind='hist') 
plt.show()  
    
    
    
    

def statistics():
    df = pd.read_csv("Library.csv")
    qty = df["Quantity"].astype(int)
    print("\n Statistics:")
    print("Total Books:", qty.sum())
    print("Average Quantity:", np.mean(qty))
    print("Maximum Quantity:", np.max(qty))
    print("Minimum Quantity:", np.min(qty))

# Menu
while True:
    print("\n=====  Library Management Menu =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Update Quantity")
    print("5. Delete Book")
    print("6. Show Book Graph")
    print("7. Show Statistics")
    print("8. Show all members")
    print("9. Issue a Book")
    print("10. Return the Book")
    print("11. Delete a member")
    print("12. Search a Member")
    print("13. Add a new member")
    print("14. Return a book")
    print("15. Show Issued Books")
    print("16. To view charts")
    print("17. Delete an issued book")
    print("18. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        display_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        
        update_quantity()
    elif choice == "5":
        delete_book()
    elif choice == "6":
        show_graph()
    elif choice == "7":
        statistics()
    elif choice =="8":
        showMembers()
    elif choice =="9":
        issueBooks()
    elif choice =="10":
        returnBook()
    elif choice =="11":
        deleteMember()
    elif choice =="12":
        searchmember()
    elif choice =="13":
        addNewMember()
    elif choice=="14":
        returnBook()
    elif choice=="15":
        showissuebooks()
    elif choice =="16":
        showCharts()
    elif choice=="17":
        deleteissuedBooks()
    elif choice == "18":
        print(" Exiting... Thank you!")
        break
    else:
        print(" Invalid choice. Try again.")
