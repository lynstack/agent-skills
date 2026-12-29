QUERY = "select customer, sum(price) from orders group by customer"


def rows(connection):
    return connection.execute(QUERY).fetchall()
