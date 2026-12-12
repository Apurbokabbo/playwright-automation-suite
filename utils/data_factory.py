import uuid
from dataclasses import dataclass


def random_email(prefix: str = "qa") -> str:
    """A new, unique email for every call."""
    return f"{prefix}_{uuid.uuid4().hex[:10]}@example.com"


@dataclass
class SignupData:
    name: str
    email: str
    password: str = "Test@1234"
    title: str = "Mr"            # "Mr" or "Mrs"
    day: str = "10"
    month: str = "May"
    year: str = "1995"
    newsletter: bool = True
    offers: bool = True
    first_name: str = "Test"
    last_name: str = "User"
    company: str = "QA Company"
    address: str = "123 Test Street"
    address2: str = "Suite 4"
    country: str = "India"        # must be a country in the site's dropdown
    state: str = "Test State"
    city: str = "Test City"
    zipcode: str = "12345"
    mobile: str = "01700000000"


def build_signup_data(**overrides) -> SignupData:
    """Signup data with a unique name and email. Pass any field to override it."""
    suffix = uuid.uuid4().hex[:8]
    values = {"name": f"QA User {suffix}", "email": random_email()}
    values.update(overrides)
    return SignupData(**values)