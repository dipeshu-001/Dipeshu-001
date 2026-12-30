from datetime import date
from pathlib import Path
import re

# Date of birth: 5 March 2004
DOB = date(2003, 3, 5)

today = date.today()
age = today.year - DOB.year

if (today.month, today.day) < (DOB.month, DOB.day):
    age -= 1

readme_path = Path("README.md")
content = readme_path.read_text(encoding="utf-8")

updated_content, replacements = re.subn(
    r"<!-- AGE_START -->.*?<!-- AGE_END -->",
    f"<!-- AGE_START -->{age}<!-- AGE_END -->",
    content,
    count=1,
)

if replacements != 1:
    raise SystemExit("Could not find the age markers in README.md.")

readme_path.write_text(updated_content, encoding="utf-8")
print(f"Updated README age to {age}.")
