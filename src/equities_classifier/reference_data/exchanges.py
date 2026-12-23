"""Exchange reference data based on ISO 10383.

provides functionality provided by deleted package finance-enums before
like exchange_records_by_market_category
"""


# ruff and mypy per file settings
#
# ruff: noqa: RUF105
#
# fmt: off


from dataclasses import dataclass
from datetime import date

from iso10383 import MCC, MIC, MICEntry


@dataclass(frozen=True, slots=True)
class ExchangeRecord:
    """Normalized exchange record based on ISO 10383."""

    mic: str
    market_name: str

    operating_mic: str
    parent_mic: str | None

    market_category_code: str
    iso_country_code: str | None

    city: str | None
    status: str

    creation_date: date
    last_update_date: date | None
    last_validation_date: date | None
    expiry_date: date | None

    institution_description: str | None
    legal_entity_name: str | None
    legal_entity_identifier: str | None

    acronym: str | None
    website: str | None
    comments: str | None

    @property
    def is_segment(self) -> bool:
        """Whether this MIC represents a segment."""
        return self.parent_mic is not None

    @property
    def is_operating_mic(self) -> bool:
        """Whether this MIC represents an operating market."""
        return not self.is_segment

    @property
    def is_active(self) -> bool:
        """Whether the MIC currently has active status."""
        return self.status == "ACTIVE"


def _to_exchange_record(entry: MICEntry) -> ExchangeRecord:
    """Convert an ISO 10383 MICEntry into an ExchangeRecord."""

    parent_mic = (
        entry.operating_mic.mic
        if entry.operating_mic is not None
        else None
    )

    return ExchangeRecord(
        mic=entry.mic,
        market_name=entry.market_name,

        operating_mic=parent_mic or entry.mic,
        parent_mic=parent_mic,

        market_category_code=entry.market_category_code.name.upper(),
        iso_country_code=(
            entry.iso_country_code.name.upper()
            if entry.iso_country_code is not None
            else None
        ),

        city=(
            entry.city.value.name
            if entry.city is not None
            else None
        ),
        status=entry.status.name.upper(),

        creation_date=entry.creation_date,
        last_update_date=entry.last_update_date,
        last_validation_date=entry.last_validation_date,
        expiry_date=entry.expiry_date,

        institution_description=entry.institution_description,
        legal_entity_name=entry.legel_entity_name,
        legal_entity_identifier=entry.legal_entity_identifier,

        acronym=entry.acronym,
        website=entry.website,
        comments=entry.comments,
    )


# Build the immutable reference data once at import time.
_EXCHANGE_RECORDS = tuple(
    _to_exchange_record(member.value)
    for member in MIC
)


def exchange_records() -> tuple[ExchangeRecord, ...]:
    """Return all available exchange records."""
    return _EXCHANGE_RECORDS


def exchange_record(mic: str) -> ExchangeRecord | None:
    """Return an exchange record by MIC."""
    mic = mic.strip().upper()

    return next(
        (record for record in _EXCHANGE_RECORDS if record.mic == mic),
        None,
    )


def exchange_records_by_market_category(
    category: str,
) -> tuple[ExchangeRecord, ...]:
    """Return exchange records belonging to a market category."""

    try:
        market_category = MCC[category.strip().lower()]
    except KeyError as exc:
        message = f"Unknown ISO 10383 market category: {category!r}"
        raise ValueError(message) from exc

    category_code = market_category.name.upper()

    return tuple(
        record
        for record in _EXCHANGE_RECORDS
        if record.market_category_code == category_code
    )


def exchange_records_by_country(
    country_code: str,
) -> tuple[ExchangeRecord, ...]:
    """Return exchange records belonging to an ISO country."""

    country_code = country_code.strip().upper()

    return tuple(
        record
        for record in _EXCHANGE_RECORDS
        if record.iso_country_code == country_code
    )


def exchange_records_by_operating_mic(
    operating_mic: str,
) -> tuple[ExchangeRecord, ...]:
    """Return all MICs belonging to an operating MIC."""

    operating_mic = operating_mic.strip().upper()

    return tuple(
        record
        for record in _EXCHANGE_RECORDS
        if record.operating_mic == operating_mic
    )
