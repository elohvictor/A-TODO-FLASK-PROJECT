# payload validation
import re


def validate_payload(payload):
    if payload is None:
        return "Payload is missing"
    if not isinstance(payload, dict):
        return "Payload must be a valid JSON object"
    if not payload:
        return "Payload cannot be empty"
    return None

#Ensure input field is present and non-empty payload
def validate_required_fields(data, field):
    if field not in data or not str(data[field]).strip():
        return f"{field.capitalize()} is required and cannot be empty"
    return None

# Ensure input field only accept alphabets, and a minimum length of 3 characters
def validate_field_length(data,field,min=3):
    if field not in data or not data[field].isalpha() or len(str(data[field])) < min:
        return f"{field.capitalize()} cannot be less than {min} alphabetic characters"
    return None

# Ensure email format is valid
def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))

#Ensure phone number us a digit and must not be less or greater than 11 digits
def validate_phone_isDigit_and_length(phone, min = 11):
    return (phone.isdigit() and len(phone) >= min)

#Phone number should start with a valid prefix
def valid_phone_format(phone):
    valid_prefixes = ['070', '080', '090', '081', '091']
    return any(phone.startswith(prifix) for prifix in valid_prefixes)

#validate phone
def validate_phone(phone):
    return validate_phone_isDigit_and_length(phone) and valid_phone_format(phone)

#Ensure input field uniqueness
def validate_unique_field(tables, field, value):
    records = tables.values() if isinstance(tables, dict) else tables
    return not any(
        record.get(field, '').lower() == value.lower()
        for record in records
    )

#Ensure input value is integer datatype
def positive_integer(value, min = 1):
    return isinstance(value, int) and value >= min

#Ensure input value is float datatype
def psitive_float(value, min = 1.0):
    return isinstance(value, float) and value >= min

#validate positive value
def psitive_value(value):
    return positive_integer(value) or psitive_float(value)

#validate task_description 
def validate_task_description(task_description, min_length =10):
    if not isinstance(task_description, str) or len(task_description.strip()) < min_length:
        return f"Task description must be a string with at least {min_length} characters"