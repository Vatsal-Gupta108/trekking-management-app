
from flask import Flask
from flask_security import Security
from flask_security.utils import hash_password
from flask_mail import Mail

from config import Config
from controllers.database import db
from controllers.models import User, Role
from controllers.user_datastore import user_datastore
from controllers.api_config import api
from controllers import authentication_apis
from controllers import crud_apis
from controllers import staff_apis
from controllers import user_apis
from controllers import admin_apis
from controllers import notification_apis
from controllers import search_apis
from flask_cors import CORS

mail = Mail()


def create_app():
    app = Flask(__name__)

    CORS(app)

    # Load project settings
    app.config.from_object(Config)

    # Connect database with Flask
    db.init_app(app)

    # Initialize Mail
    mail.init_app(app)

    # Setup Flask Security
    Security(app, user_datastore)

    # Initialize APIs (all controllers have added resources to the centralized api)
    api.init_app(app)

    with app.app_context():

        # Create all database tables
        db.create_all()

        # Create default roles
        if not user_datastore.find_role("Admin"):
            user_datastore.create_role(name="Admin", description="Application Admin")

        if not user_datastore.find_role("Staff"):
            user_datastore.create_role(name="Staff", description="Trek Staff")

        if not user_datastore.find_role("User"):
            user_datastore.create_role(name="User", description="Trek User")

        db.session.commit()

        # Create default admin
        if not user_datastore.find_user(email="admin@gmail.com"):

            admin = user_datastore.create_user(
                name="Admin",
                email="admin@gmail.com",
                password=hash_password("admin123"),
                active=True
            )

            admin_role = user_datastore.find_role("Admin")
            user_datastore.add_role_to_user(admin, admin_role)

            db.session.commit()

    @app.route("/")
    def home():
        return "Trekking Management Application is Running Successfully!"

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)