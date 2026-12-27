"""Validate customer CSV before loading to Snowflake."""
import csv
import sys


def validate(path):
    errors = []
    seen = set()
    with open(path, newline="") as fh:
        for i, row in enumerate(csv.DictReader(fh), start=2):
            if not row["customer_id"] or not row["email"]:
                errors.append(f"line {i}: missing customer_id/email")
            if row["customer_id"] in seen:
                errors.append(f"line {i}: duplicate customer_id {row['customer_id']}")
            seen.add(row["customer_id"])
            if "@" not in row["email"]:
                errors.append(f"line {i}: invalid email")
    return errors


if __name__ == "__main__":
    problems = validate(sys.argv[1] if len(sys.argv) > 1 else "data/customers.csv")
    print("\n".join(problems) if problems else "OK: no validation errors")
    raise SystemExit(1 if problems else 0)
