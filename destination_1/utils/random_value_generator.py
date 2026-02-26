import random
import string
from datetime import datetime, timedelta


def generate_random_value(field_type, field_id=None):
    """
    Generate realistic random values based on field type and field id
    """

    # SPECIAL ENUM / DROPDOWN FIELDS FIRST (IMPORTANT)

    if field_id == "gender":
        return random.choice(["Male", "Female"])

    if field_id == "position":
        return random.choice(["Data Analyst", "Software Engineer", "Manager"])

    if field_id == "highest_qualification":
        return random.choice(["Bachelor's", "Master's", "PhD"])

    if field_id == "marital_status":
        return random.choice(["Single", "Married"])

    if field_id == "nationality":
        return random.choice(["Indian", "American", "European", "Other"])

    # DATE FIELD

    if field_id == "dob":
        start_date = datetime(1985, 1, 1)
        end_date = datetime(2005, 12, 31)
        delta = end_date - start_date
        random_days = random.randint(0, delta.days)
        dob = start_date + timedelta(days=random_days)
        return dob.strftime("%Y-%m-%d")

    # TEXT FIELDS

    if field_type == "text":

        if field_id == "name":
            return random.choice(["Mukesh", "Riya", "Rahul", "Sneha", "Amit", "Priya"])

        if field_id == "email":
            name = random.choice(["user", "test", "demo", "sample"])
            return f"{name}{random.randint(1,999)}@gmail.com"

        if field_id == "phone":
            return str(random.randint(9000000000, 9999999999))

        if field_id == "address":
            return random.choice(["MG Road", "Andheri West", "Bandra", "Whitefield"])

        if field_id == "city":
            return random.choice(["Mumbai", "Pune", "Bangalore", "Delhi"])

        if field_id == "state":
            return random.choice(["Maharashtra", "Karnataka", "Delhi"])

        if field_id == "country":
            return "India"

        if field_id == "linkedin":
            return "https://linkedin.com/in/testprofile"

        if field_id == "portfolio":
            return "https://portfolio.com/demo"

        if field_id == "current_company":
            return random.choice(["TCS", "Infosys", "Wipro", "Accenture"])

        # fallback text
        return ''.join(random.choices(string.ascii_letters, k=8))

    # INTEGER FIELDS

    elif field_type == "int":

        if field_id == "pincode":
            return random.randint(400000, 499999)

        if field_id == "age":
            return random.randint(20, 45)

        if field_id == "experience_years":
            return random.randint(0, 15)

        if field_id == "notice_period":
            return random.randint(0, 90)

        return random.randint(1, 100)

    # FLOAT FIELDS

    elif field_type == "float":

        if field_id == "annual_income":
            return round(random.uniform(3.0, 25.0), 2)  # LPA

        return round(random.uniform(1.0, 100.0), 2)

    # LIST FIELDS (checkbox)

    elif field_type == "list":

        skills_pool = ["Python", "JavaScript", "SQL", "Finance Modeling"]
        return random.sample(skills_pool, random.randint(1, 3))

    # DEFAULT FALLBACK

    return "TestValue"
