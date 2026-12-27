import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from validate import validate


def test_validate_flags_duplicates(tmp_path):
    path = tmp_path / "customers.csv"
    path.write_text(
        "customer_id,name,email,country,updated_at\n"
        "101,Alice,alice@example.com,us,2026-01-01 10:00:00\n"
        "101,Alice,alice@example.com,us,2026-01-02 10:00:00\n"
    )
    assert any("duplicate" in e for e in validate(str(path)))


def test_validate_ok(tmp_path):
    path = tmp_path / "customers.csv"
    path.write_text(
        "customer_id,name,email,country,updated_at\n"
        "101,Alice,alice@example.com,us,2026-01-01 10:00:00\n"
    )
    assert validate(str(path)) == []
