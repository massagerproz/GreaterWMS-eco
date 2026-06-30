cat >> .jules/bolt.md <<'MD_EOF'

## 2024-05-24 - SerializerMethodField Overuse
**Learning:** `SerializerMethodField` is used extensively in DRF serializers across the codebase (e.g. `cyclecount/serializers.py`, `stock/serializers.py`). In some cases, the methods are just returning hardcoded `0` or `''` strings. When these serializers are iterated over large datasets (like in the `FileDownloadView` CSV generation via `StreamingHttpResponse`), the overhead of repeatedly calling these Python methods per row can be extremely high compared to just returning a constant or calculating it more efficiently.
**Action:** Replace `SerializerMethodField` with more direct fields where possible, or annotate the querysets. In the case of hardcoded returns, replace them with a `CharField` or `IntegerField` with a `default` value, or simply don't use a method field.
MD_EOF
