import os

class Config:

    # Secret key for session and security
    SECRET_KEY = "trekking-secret-key"

    # SQLite database location
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(os.path.dirname(__file__), "trekking.db")

    # Disable modification tracking
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Password hashing method
    SECURITY_PASSWORD_HASH = "bcrypt"

    # Salt used while hashing password
    SECURITY_PASSWORD_SALT = "trekking-salt"

    # Login using session
    SECURITY_TOKEN_AUTHENTICATION_HEADER = "Authentication"

    # Allow user login
    SECURITY_LOGIN_WITHOUT_CONFIRMATION = True

    # Avoid conflict with custom RESTful /login endpoint
    SECURITY_LOGIN_URL = "/fs-login"

    # Flask-Mail SMTP settings for MailHog
    MAIL_SERVER = "localhost"
    MAIL_PORT = 1025
    MAIL_USE_TLS = False
    MAIL_USE_SSL = False
    MAIL_DEFAULT_SENDER = "noreply@trekking.com"