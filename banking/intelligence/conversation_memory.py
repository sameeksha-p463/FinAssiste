import re


class ConversationMemory:

    def __init__(self):
        self.context = {}

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if value is not None:
                self.context[key] = value

    def get(self, key, default=None):
        return self.context.get(key, default)

    def get_all(self):
        return self.context.copy()

    def has(self, key):
        return key in self.context

    def clear(self):
        self.context.clear()

    def reset(self):
        self.context = {}


# ==================================================
# EXTRACT NUMBER
# ==================================================

def extract_number(text):

    if not text:
        return None

    text = str(text).replace(",", "")

    match = re.search(
        r"\d+(?:\.\d+)?",
        text
    )

    if match:

        value = match.group()

        if "." in value:
            return float(value)

        return int(value)

    return None


# ==================================================
# EXTRACT AMOUNT
# ==================================================

def extract_amount(text):

    if not text:
        return None

    text = str(text).lower().replace(",", "")

    match = re.search(
        r"(?:₹|rs\.?|inr)?\s*"
        r"(\d+(?:\.\d+)?)"
        r"\s*(lakh|lakhs|crore|crores|k)?",
        text
    )

    if not match:
        return None

    amount = float(match.group(1))

    unit = match.group(2)

    if unit in ["lakh", "lakhs"]:
        amount *= 100000

    elif unit in ["crore", "crores"]:
        amount *= 10000000

    elif unit == "k":
        amount *= 1000

    return int(amount)


# ==================================================
# EXTRACT YEARS
# ==================================================

def extract_years(text):

    if not text:
        return None

    text = str(text).lower()

    match = re.search(
        r"(\d+(?:\.\d+)?)\s*"
        r"(?:year|years|yr|yrs)",
        text
    )

    if match:
        return float(match.group(1))

    return None


# ==================================================
# EXTRACT INCOME
# ==================================================

def extract_income(text):

    if not text:
        return None

    text = str(text).lower().replace(",", "")

    patterns = [

        r"(?:monthly income|monthly salary)"
        r"\s*(?:is|of|around|about)?"
        r"\s*(?:₹|rs\.?|inr)?"
        r"\s*(\d+(?:\.\d+)?)",

        r"(?:salary|income|earn|earning)"
        r"\s*(?:is|of|around|about)?"
        r"\s*(?:₹|rs\.?|inr)?"
        r"\s*(\d+(?:\.\d+)?)"

    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text
        )

        if match:
            return float(match.group(1))

    return None


# ==================================================
# EXTRACT EXISTING EMI
# ==================================================

def extract_emi(text):

    if not text:
        return None

    text = str(text).lower().replace(",", "")

    pattern = (
        r"(?:existing emi|current emi|emi)"
        r"\s*(?:is|of|around|about)?"
        r"\s*(?:₹|rs\.?|inr)?"
        r"\s*(\d+(?:\.\d+)?)"
    )

    match = re.search(
        pattern,
        text
    )

    if match:
        return float(match.group(1))

    return None


# ==================================================
# EXTRACT LOAN AMOUNT
# ==================================================

def extract_loan_amount(text):

    if not text:
        return None

    text = str(text).lower().replace(",", "")

    patterns = [

        r"(?:loan amount|loan)"
        r"\s*(?:is|of|for|around|about)?"
        r"\s*(?:₹|rs\.?|inr)?"
        r"\s*(\d+(?:\.\d+)?)",

        r"(?:need|borrow)"
        r"\s*(?:₹|rs\.?|inr)?"
        r"\s*(\d+(?:\.\d+)?)"

    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text
        )

        if match:
            return float(match.group(1))

    return None