# Data Directory

Store only data that may be lawfully and ethically shared.

Suggested organization:
- sample/ — small synthetic or openly licensed examples.
- raw/ — immutable source observations; do not commit by default.
- processed/ — generated, documented transformations; do not commit by default.
- metadata/ — data dictionaries, provenance, and schema documentation.

Every dataset must have a stable identifier, source or collection method, date, units, geographic/temporal coverage, license or sharing status, processing history, and known limitations.

Never commit passwords, API keys, personal data, confidential industrial records, or restricted datasets. Keep raw observations unchanged and make processing reproducible with Python scripts.
