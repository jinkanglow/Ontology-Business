# 08-repair — Stage contract

Repair targeted JSON shards only; never edit generated YAML. Read check-report.json, merged/merge-report.json, quality-report.json, yaml/validation-report.json and selftest-report.json. Locate issues using where, ptr and refs; fix at most ten issues per iteration. Resolve unknown fields using schema, missing IDs using skeleton, and inconsistent reverse links using actual business meaning. Rerun check, merge --strict, quality --strict, quality --release, toyaml, render --strict and selftest. Preserve the 80-point release gate and zero-error requirement. Do not invent facts or pad models to remove warnings.

See `schema/closed-fields.json` for the complete field contract.
