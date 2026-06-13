from database import conn,cursor

def add_product():

    product=input("Product Name: ")
    price=float(input("Price: "))
    stock=int(input("Stock: "))

    query="""
    INSERT INTO products(product_name,price,stock)
    VALUES(%s,%s,%s)
    """

    cursor.execute(query,(product,price,stock))
    conn.commit()

    print("Product Added")