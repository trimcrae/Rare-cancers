import re

SEP = r"(?:\s*/\s*|\s+(?:out of |of )\s*)"
F = r"(?<![\d.])(?P<num>\d+)" + SEP + r"(?P<den>\d+)(?![\d.])"
P = r"(?<![\d.])(?P<pct>\d+(?:\.\d+)?)\s*(?:%|percent)"
J = r"\s*[(\[]\s*"


def pairs(s):
    out = []
    for form in [F + J + P, P + J + F]:
        for m in re.finditer(form, s, re.IGNORECASE):
            num, den, pct = m.group("num", "den", "pct")
            if int(den):
                d = len(pct.split(".")[1]) if "." in pct else 0
                diff = 2 * abs(
                    100 * int(num) * 10**d - int(pct.replace(".", "")) * int(den)
                )
                out.append(
                    (
                        m.start(),
                        m.end(),
                        num,
                        den,
                        pct,
                        "outside" if diff > int(den) else "within",
                    )
                )
    return sorted(out)
