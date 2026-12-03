from building_energy_standards_data.query.fetch.database_table import (
    fetch_records_from_table_by_key_values,
)

TABLE = "level_3_lighting_90_1_2016"
FIELD = "lighting_secondary_space_type"


def test_fetch_records_by_key_values_with_a_quote_in_the_value(conn):
    # Space type names such as "Nurse's Station" and "Judges' Chambers" ship in
    # the database, so a lookup on one has to survive the quote.
    records = fetch_records_from_table_by_key_values(conn, TABLE)
    quoted = sorted({r[FIELD] for r in records if r[FIELD] and "'" in r[FIELD]})
    assert quoted, f"no {FIELD} value in {TABLE} contains a quote"

    for value in quoted:
        found = fetch_records_from_table_by_key_values(conn, TABLE, {FIELD: value})
        assert [r[FIELD] for r in found] == [value]


def test_fetch_records_by_key_values_without_a_quote_in_the_value(conn):
    found = fetch_records_from_table_by_key_values(
        conn, TABLE, {"lighting_primary_space_type": "Office"}
    )
    assert found
    assert {r["lighting_primary_space_type"] for r in found} == {"Office"}
