
# Cleaning Decisions

1. Exact duplicate customer and order rows were removed because they repeat identical records.

2. City names were normalized to one standard Azerbaijani spelling.

3. Missing and non-numeric amounts were treated as invalid values.

4. Negative amounts were excluded from the analytical dataset.

5. Extreme amounts above the 99th percentile were excluded from the analytical dataset.

6. Invalid and future order dates were excluded.
