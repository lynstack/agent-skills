from unittest.mock import MagicMock

from services.billing.orders import rows


def test_rows():
    connection = MagicMock()
    assert rows(connection) is not None


def test_rows_runs_a_query():
    connection = MagicMock()
    rows(connection)
    connection.execute.assert_called()
