QUERY = "select id, customer from orders where ordered_at > now() - interval '1 day'"


def rows(connection):
    return connection.execute(QUERY).fetchall()
