"""How old is the Moon on a given day?"""

import sys
from datetime import date

NEW_MOON = date(2000, 1, 6)  # a day that had a new moon
MONTH = 29.530589            # days from one new moon to the next

# tag::age[]
def age(day):
    return (day - NEW_MOON).days % MONTH
# end::age[]

# tag::phase[]
PHASES = ["new", "waxing crescent", "first quarter",
          "waxing gibbous", "full", "waning gibbous",
          "last quarter", "waning crescent"]

def phase(day):
    eighths = round(age(day) / MONTH * 8)
    return PHASES[eighths % 8]
# end::phase[]

for text in sys.argv[1:]:
    day = date.fromisoformat(text)
    print(f"{day}  {age(day):4.1f} days  {phase(day)}")
