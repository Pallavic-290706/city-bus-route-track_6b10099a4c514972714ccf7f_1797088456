import os

class Config:

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "dev-only-change-this-secret"
    )

    SQLALCHEMY_DATABASE_URI = "sqlite:///bus_tracking.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False
