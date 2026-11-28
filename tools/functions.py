"""Read-only helpers and transparent estimates for the chatbot."""

from urllib.parse import quote_plus


def estimate_ordinary_pay(hourly_rate: float, regular_hours: float, night_hours: float = 0, overtime_hours: float = 0):
    """Rough ordinary-day pay illustration; deliberately excludes complex cases."""
    base = hourly_rate * regular_hours
    night = hourly_rate * night_hours * 0.10
    overtime = hourly_rate * overtime_hours * 1.25
    return {
        "currency": "PHP",
        "estimated_regular_pay": round(base, 2),
        "illustrative_night_differential": round(night, 2),
        "illustrative_ordinary_day_overtime_pay": round(overtime, 2),
        "illustrative_total_before_deductions": round(base + night + overtime, 2),
        "assumptions": [
            "Inputs are hourly rates and hours for one ordinary workday.",
            "The illustration uses a 10% night differential and 125% overtime rate as basic reference assumptions; confirm coverage and current rules with DOLE.",
            "It excludes breaks, holiday/rest-day rates, deductions, taxes, allowances, contract terms, exemptions, and employer payroll rounding.",
            "This is an educational estimate, not a payroll determination or legal conclusion.",
        ],
        "source": "DOLE, Book 3 – Conditions of Employment: https://dole.gov.ph/book-3-conditions-of-employment/",
    }


PAYSLIP_TERMS = {
    "basic pay": "The base compensation for work, before separate additions or deductions. Check the employment agreement and applicable wage rules for how your rate is set.",
    "gross pay": "Pay before deductions. The payslip may show regular pay and separate items such as overtime or differentials.",
    "net pay": "The take-home amount after the listed deductions are subtracted from gross pay. This tool cannot verify whether a particular deduction is correct.",
    "deduction": "An amount subtracted from gross pay. Ask payroll for an explanation of any item you do not recognize; this chatbot cannot determine whether it is lawful in your specific situation.",
    "overtime": "Pay related to work beyond regular hours, subject to applicable rules and the facts of the schedule. The basic calculator only illustrates ordinary-day hours.",
    "night shift differential": "An additional pay concept for covered work during night hours. See the official DOLE source for the rule and verify how it applies to your circumstances.",
    "allowance": "A separate amount an employer may provide under applicable rules or company policy. Its treatment can depend on the type of allowance and the arrangement.",
    "withholding tax": "Income tax withheld from pay and remitted under tax rules. This project does not calculate tax or validate an amount.",
    "sss": "A payslip label often referring to an employee contribution to the Social Security System. Contribution amounts depend on current official schedules; this tool does not calculate them.",
    "philhealth": "A payslip label often referring to a PhilHealth contribution. Check current official guidance for the applicable amount.",
    "pag-ibig": "A payslip label often referring to a Pag-IBIG Fund contribution. Check current official guidance for the applicable amount.",
}


def explain_payslip_term(term: str):
    key = " ".join(term.lower().strip().split())
    if key not in PAYSLIP_TERMS:
        return {
            "term": term,
            "explanation": "I do not have a verified explanation for that exact term. Check with payroll or find an official resource; do not share personal identifiers or an unredacted payslip.",
            "known_terms": sorted(PAYSLIP_TERMS),
        }
    return {
        "term": term,
        "explanation": PAYSLIP_TERMS[key],
        "source": "DOLE, Book 3 – Conditions of Employment: https://dole.gov.ph/book-3-conditions-of-employment/",
    }


RESOURCES = [
    {"name": "DOLE – Book 3: Conditions of Employment", "description": "Official Department of Labor and Employment reference for conditions of employment, including working time and wage-related topics.", "url": "https://dole.gov.ph/book-3-conditions-of-employment/", "topics": "pay wages working hours overtime night shift rest day conditions employment"},
    {"name": "DOLE e-Services", "description": "DOLE directory of online services, including the Assistance for Request Management System / SEnA service.", "url": "https://dole.gov.ph/e-services/", "topics": "help assistance sena dispute agency official contact"},
    {"name": "DOLE Assistance for Request Management System (ARMS)", "description": "Official DOLE portal for information and online requests for assistance through SEnA. Check the site for current instructions and eligibility.", "url": "https://arms.dole.gov.ph/", "topics": "help assistance sena request dispute complaint support"},
    {"name": "National Wages and Productivity Commission", "description": "Official commission for wage orders and wage-related information. Check the latest order applicable to the work location.", "url": "https://nwpc.dole.gov.ph/", "topics": "minimum wage wage order rates region salary"},
    {"name": "DOLE Labor Law Compliance System", "description": "Official DOLE online service for labor law compliance information and processes.", "url": "https://llcs.dole.gov.ph/", "topics": "compliance workplace labor law standards inspection"},
]


def find_official_resource(query: str):
    terms = {word for word in quote_plus(query.lower()).replace("+", " ").split() if len(word) > 2}
    ranked = []
    for item in RESOURCES:
        haystack = (item["name"] + " " + item["description"] + " " + item["topics"]).lower()
        score = sum(haystack.count(term) for term in terms)
        if score:
            ranked.append((score, item))
    ranked.sort(key=lambda pair: pair[0], reverse=True)
    return {"resources": [item for _, item in ranked[:3]], "message": "" if ranked else "No matching entry in the curated directory. Check the DOLE homepage for current links: https://dole.gov.ph/"}
