import mysql.connector

class book:
    def __init__(self):
        try:
            self.con=mysql.connector.connect(user='root',password='tiger',host='localhost',database='book_db')
            print(self.con)
        except:
            print('connection is failed')

    def create(self,book_id,key_title,author,category,price,stock):
        try:
            cursor = self.con.cursor()
            query = "insert into books(book_id,key_title,author,category,price,stock)values(%s,%s,%s,%s,%s,%s)"
            data = (book_id,key_title,author,category,price,stock)
            cursor.execute(query, data)
            self.con.commit()
            print('insertion success')

        except:
            print('insertion failed')

    def read(self):
        try:
            cursor = self.con.cursor()
            query = "select * from books"
            cursor.execute(query)
            records = cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print("no records")

        except:
            print("failed")

    def retrieve(self,book_id):
        try:
            cursor = self.con.cursor()
            query = "select * from books where id=%s"
            data = (book_id,)
            cursor.execute(query, data)
            records = cursor.fetchone()
            if records:
                print(records)
            else:
                print("no records")

        except:
            print("failed")

    def update(self,price):
        try:
            cursor = self.con.cursor()
            query = "update books set price=%s where id=%s"
            data = (price,)
            cursor.execute(query, data)
            self.con.commit()
            if cursor.rowcount > 0:
                print("update success")
            else:
                print("no records")

        except:
            print("failed")

    def delete(self,book_id):
        try:
            cursor = self.con.cursor()
            query = "delete from books where id=%s"
            data = (book_id,)
            cursor.execute(query, data)
            self.con.commit()
            if cursor.rowcount > 0:
                print("delete success")
            else:
                print("no records")

        except:
            print("failed")

b=book


while(1):
    print('1.create')
    print('2.read')
    print('3.retrieve')
    print('4.update')
    print('5.delete')
    print('6.exit')

    ch = int(input('Enter your choice:'))
    if ch == 1:
        i=int(input('Enter your book_id:'))
        t=input('Enter your key_title:')
        a=input('Enter your author:')
        c=input('Enter your category:')
        p=int(input('Enter your price:'))
        s=int(input('Enter your stock:'))
        b.create(i,t,a,c,p,s)

    elif ch==2:
        b.read()

    elif ch==3:
        i=int(input('Enter your book_id:'))
        b.retrieve(i)

    elif ch==4:
        p=int(input('Enter your price:'))
        b.update(p)

    elif ch==5:
        i = int(input('Enter your book_id:'))
        b.delete(i)

    else:
        exit()


#display books priced below 500 using the sql WHERE clause
select * from books where price<500

select category, COUNT(*)
from books group by category;

select distinct price from books order by price desc limit 1 offset 1


