
VALID_LOGIN_DATA = [
    ("standard_user", "success"),
    ("performance_glitch_user", "success"),
    ("locked_out_user", "locked"),
    ("problem_user", "success"),
    ("error_user", "success"),
    ("visual_user", "success")
]


INVALID_LOGIN_DATA = [
    ("invalid_user", "secret_sauce",
     "Username and password do not match"),

    ("standard_user", "wrong_password",
     "Username and password do not match"),

    ("", "secret_sauce",
     "Username is required"),

    ("standard_user", "",
     "Password is required")
]

