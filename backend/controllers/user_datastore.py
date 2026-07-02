from flask_security import SQLAlchemyUserDatastore
from controllers.database import db
from controllers.models import User, Role

# Flask Security uses this object to manage users and roles
# Flask Security uses User and Role tables
user_datastore = SQLAlchemyUserDatastore(db, User, Role)