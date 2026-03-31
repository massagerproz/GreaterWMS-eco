## 2024-05-20 - Recursive List Sum Anti-Pattern
**Learning:** Found an extremely inefficient recursive `sumOfList` function in `utils/datasolve.py`. It created an O(N) stack depth, which was >100x slower than the built-in `sum()` function and prone to `RecursionError` for large lists.
**Action:** Replaced the recursion with the built-in `sum(lst[:size])` function to improve performance and prevent stack overflow.
