mkdir -p .jules
cat > .jules/bolt.md <<'MD_EOF'
## 2024-05-24 - Database Indexes Missing for Frequent Queries
**Learning:** The GreaterWMS codebase uses the `exists()` query extensively across many views (over 100 times) to validate uniqueness and foreign key relationships before creating or updating records. These queries frequently filter on `openid` and `[model_specific_code]` (e.g., `openid` and `goods_code` in the `goods` app). However, inspecting the SQLite database reveals NO custom indexes exist on these models.
**Action:** Adding compound indexes on `(openid, [field_name])` across frequently queried models like `goods`, `goodsunit`, `goodsclass`, `goodsbrand`, etc., will significantly speed up validation checks.
MD_EOF
