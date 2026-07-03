from flask import request
from flask_restful import Resource
from flask_security import auth_required, logout_user
from flask_security.utils import hash_password, verify_password


from controllers.database import db
from controllers.models import User
from controllers.user_datastore import user_datastore
from controllers.api_config import api


class RegisterAPI(Resource):

    def post(self):

        data = request.get_json()

        # Check if email already exists
        if User.query.filter_by(email=data["email"]).first():
            return {"message": "Email already exists"}, 400

        # Create new user
        user = user_datastore.create_user(
            name=data["name"],
            email=data["email"],
            password=hash_password(data["password"]),
            phone=data.get("phone"),
            active=True
        )

        # Give User role
        role = user_datastore.find_role("User")
        if role:
            user_datastore.add_role_to_user(user, role)

        db.session.commit()

        return {"message": "Registration Successful"}, 201


class LoginAPI(Resource):

    def post(self):

        data = request.get_json()

        # Find user using email
        user = User.query.filter_by(email=data["email"]).first()

        if not user:
            return {"message": "Invalid Email"}, 404

        # Check password
        if not verify_password(data["password"], user.password):
            return {"message": "Invalid Password"}, 401

        # Check if user is deactivated
        if not user.active:
            return {"message": "Account Deactivated"}, 403

        # Check if staff is inactive
        from controllers.models import StaffProfile
        staff = StaffProfile.query.filter_by(user_id=user.id).first()
        if staff and staff.status == "Inactive":
            return {"message": "Staff Account Inactive"}, 403
        
        # Get first role of logged in user
        role = user.roles[0].name if user.roles else "User"

        # Generate auth token
        auth_token = user.get_auth_token()

        return {
            "message": "Login Successful",
            "user_id": user.id,
            "name": user.name,
            "role": role,
            "auth_token": auth_token
        }, 200


class LogoutAPI(Resource):
    method_decorators = [auth_required('token')]

    def post(self):
        logout_user()
        return {"message": "Logout Successful"}, 200


# Register API routes
api.add_resource(RegisterAPI, "/register")
api.add_resource(LoginAPI, "/login")
api.add_resource(LogoutAPI, "/logout")