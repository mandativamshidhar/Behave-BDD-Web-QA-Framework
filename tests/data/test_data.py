VALID_USER = {
    "username": "tomsmith",
    "password": "SuperSecretPassword!",
}

INVALID_USERS = [
    {"username": "wronguser",  "password": "SuperSecretPassword!"},
    {"username": "tomsmith",   "password": "wrongpassword"},
    {"username": "",           "password": ""},
]

DROPDOWN_OPTIONS = ["Option 1", "Option 2"]

MESSAGES = {
    "login_success":  "You logged into a secure area!",
    "login_failure":  "Your username is invalid!",
    "logout_success": "You logged out of the secure area!",
}
