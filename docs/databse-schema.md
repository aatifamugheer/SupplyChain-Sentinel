# SupplyChain Sentinel Database Design

## Database
PostgreSQL

## Primary Key
UUID

## Relationships

- One product can have many inventory batches.
- One warehouse can contain many inventory batches.
- One batch can have many sensor readings.
- One batch can have many quality inspections.
- One incident can trigger multiple agent runs.
- One incident can generate multiple recommendations.
- One recommendation can have approval records.
- One approved recommendation can initiate transfers.

## Data Types

- UUID: Primary and foreign keys
- VARCHAR: Text fields
- NUMERIC: Quantities and financial values
- TIMESTAMPTZ: Date and time
- JSONB: Flexible evidence and agent outputspy -3.13 -m venv .venv