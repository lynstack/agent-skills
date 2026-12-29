QUERY = "select distinct customer from orders"


def rows(connection):
    return connection.execute(QUERY).fetchall()
