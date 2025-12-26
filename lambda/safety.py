import re

DANGEROUS_KEYWORDS = [
    "delete", "drop", "truncate", "alter",
    "update", "insert", "grant", "revoke"
]

def classify_sql(sql):
    """
    Returns (is_safe, reasons)
    """
    reasons = []

    lowered = sql.lower()

    for kw in DANGEROUS_KEYWORDS:
        if re.search(rf"\b{kw}\b", lowered):
            reasons.append(f"contains keyword: {kw.upper()}")

    if not lowered.strip().startswith("select"):
        reasons.append("query is not SELECT only")

    if "limit" not in lowered:
        reasons.append("missing LIMIT clause")

    return (len(reasons) == 0, reasons)
