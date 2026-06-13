from database import conn,cursor

def add_customer():

    name=input("Name: ")
    email=input("Email: ")
    phone=input("Phone: ")

    query="""
    INSERT INTO customers(name,email,phone)
    VALUES(%s,%s,%s)
    """

    cursor.execute(query,(name,email,phone))
    conn.commit()

    print("Customer Added")