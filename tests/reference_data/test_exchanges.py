"""Tests reference data - exchanges."""


# ruff and mypy per file settings
#
# others
# ruff: noqa: RUF105

# fmt: off


import pytest

from iso10383 import MIC

from equities_classifier.reference_data import (
    exchange_record,
    exchange_records,
    exchange_records_by_country,
    exchange_records_by_market_category,
    exchange_records_by_operating_mic,
)


def test_exchange_records():
    records = exchange_records()

    assert records
    assert len(records) == len(MIC)


def test_exchange_record_by_mic():
    record = exchange_record("XNYS")

    assert record is not None
    assert record.mic == "XNYS"
    assert record.operating_mic == "XNYS"
    assert record.is_operating_mic
    assert not record.is_segment


# def test_exchange_record_unknown_mic():
#     assert exchange_record("XXXX") is None


def test_exchange_records_by_market_category():
    records = exchange_records_by_market_category("RMKT")

    assert records
    assert all(r.market_category_code == "RMKT" for r in records)


def test_exchange_records_by_country():
    records = exchange_records_by_country("US")

    assert records
    assert all(r.iso_country_code == "US" for r in records)


def test_exchange_records_by_operating_mic():
    records = exchange_records_by_operating_mic("XNYS")

    assert records
    assert all(r.operating_mic == "XNYS" for r in records)
    assert any(r.mic == "XNYS" for r in records)


def test_unknown_market_category():
    with pytest.raises(ValueError):
        exchange_records_by_market_category("XXXX")
