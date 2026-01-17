from datetime import datetime
    
def validate_age(age_value):
    try:
        age = int(age_value)
    except ValueError:
        return False, "Age must be a number"

    if age < 18 or age > 80:
        return False, "Age must be between 18 and 80"

    return True, None


def validate_gender(gender_value):
    if not gender_value:
        return False, "Gender is required"

    gender = gender_value.upper()

    if gender not in ["M", "F", "O"]:
        return False, "Gender must be M, F, or O"

    return True, None



def validate_date(date_value):
    if not date_value:
        return False, "Enrollment date is required"

    try:
        datetime.strptime(date_value, "%Y-%m-%d")
        return True, None
    except ValueError:
        return False, "Date must be in YYYY-MM-DD format"
    
def validate_participant(data):
    errors = []

    valid, error = validate_age(data.get("age"))
    if not valid:
        errors.append(error)

    valid, error = validate_gender(data.get("gender"))
    if not valid:
        errors.append(error)

    valid, error = validate_date(data.get("enrollment_date"))
    if not valid:
        errors.append(error)

    if errors:
        return False, errors

    return True, "Valid record"

