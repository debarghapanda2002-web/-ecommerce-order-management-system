from database import conn,cursor

def place_order():

    customer_id=int(input("Customer ID: "))
    product_id=int(input("Product ID: "))
    quantity=int(input("Quantity: "))

    cursor.execute(
        "SELECT price,stock FROM products WHERE product_id=%s",
        (product_id,)
    )

    product=cursor.fetchone()

    if product:

        price=product[0]
        stock=product[1]

        if quantity<=stock:

            total=price*quantity

            cursor.execute(
                """
                INSERT INTO orders
                (customer_id,order_date,total_amount)
                VALUES(%s,CURDATE(),%s)
                """,
                (customer_id,total)
            )

            cursor.execute(
                """
                UPDATE products
                SET stock=stock-%s
                WHERE product_id=%s
                """,
                (quantity,product_id)
            )

            conn.commit()

            print("Order Placed Successfully")

        else:
            print("Insufficient Stock")