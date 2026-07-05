from flask import request
from flask_restful import Resource
from flask_security import roles_required


from controllers.database import db
from controllers.models import User, Trek, Booking, StaffProfile
from controllers.api_config import api



class AdminDashboardAPI(Resource):
    method_decorators = [roles_required('Admin')]


    # Show dashboard details
    def get(self):

        return {
            "total_users": User.query.count(),
            "total_staff": StaffProfile.query.count(),
            "total_treks": Trek.query.count(),
            "total_bookings": Booking.query.count()
        }, 200


# Register API
api.add_resource(AdminDashboardAPI, "/admin/dashboard")


class AdminTrekAPI(Resource):
    method_decorators = [roles_required('Admin')]


    # Get all treks
    def get(self):

        treks = Trek.query.all()

        data = []

        for trek in treks:

            data.append({
                "id": trek.id,
                "name": trek.name,
                "location": trek.location,
                "difficulty": trek.difficulty,
                "duration": trek.duration,
                "price": trek.price,
                "available_slots": trek.available_slots,
                "status": trek.status,
                "staff_id": trek.staff_id,
                "description": trek.description
            })

        return data, 200

    # Add new trek
    def post(self):

        data = request.get_json()

        trek = Trek(
            name=data["name"],
            location=data["location"],
            difficulty=data["difficulty"],
            duration=data["duration"],
            price=data["price"],
            description=data["description"],
            available_slots=data["available_slots"],
            status=data["status"],
            staff_id=data.get("staff_id")
        )

        db.session.add(trek)
        db.session.commit()

        # Clear Redis cache
        from controllers.cache import invalidate_trek_cache
        invalidate_trek_cache()

        return {"message": "Trek Added Successfully"}, 201


class TrekDetailsAPI(Resource):
    method_decorators = [roles_required('Admin')]


    # Get trek details
    def get(self, trek_id):

        trek = Trek.query.get(trek_id)

        if not trek:
            return {"message": "Trek not found"}, 404

        return {
            "id": trek.id,
            "name": trek.name,
            "location": trek.location,
            "difficulty": trek.difficulty,
            "duration": trek.duration,
            "price": trek.price,
            "available_slots": trek.available_slots,
            "description": trek.description,
            "status": trek.status,
            "staff_id": trek.staff_id
        }, 200

    # Update trek
    def put(self, trek_id):

        trek = Trek.query.get(trek_id)

        if not trek:
            return {"message": "Trek not found"}, 404

        data = request.get_json()

        trek.name = data["name"]
        trek.location = data["location"]
        trek.difficulty = data["difficulty"]
        trek.duration = data["duration"]
        trek.price = data["price"]
        trek.description = data["description"]
        trek.available_slots = data["available_slots"]
        trek.status = data["status"]
        trek.staff_id = data.get("staff_id")

        db.session.commit()

        # Clear Redis cache
        from controllers.cache import invalidate_trek_cache
        invalidate_trek_cache()

        return {"message": "Trek Updated Successfully"}, 200

    # Delete trek
    def delete(self, trek_id):

        trek = Trek.query.get(trek_id)

        if not trek:
            return {"message": "Trek not found"}, 404

        db.session.delete(trek)
        db.session.commit()

        # Clear Redis cache
        from controllers.cache import invalidate_trek_cache
        invalidate_trek_cache()

        return {"message": "Trek Deleted Successfully"}, 200


api.add_resource(AdminTrekAPI, "/admin/treks")
api.add_resource(TrekDetailsAPI, "/admin/treks/<int:trek_id>")


class AdminStaffAPI(Resource):
    method_decorators = [roles_required('Admin')]


    # Get all staff members
    def get(self):

        staff_members = StaffProfile.query.all()

        data = []

        for staff in staff_members:

            user = User.query.get(staff.user_id)

            if user:

                data.append({
                    "id": staff.id,
                    "user_id": user.id,
                    "name": user.name,
                    "email": user.email,
                    "phone": user.phone,
                    "status": staff.status
                })

        return data, 200

    # Add a new staff member
    def post(self):

        data = request.get_json()

        if User.query.filter_by(email=data["email"]).first():
            return {"message": "Email already exists"}, 400

        from flask_security.utils import hash_password
        from controllers.user_datastore import user_datastore

        user = user_datastore.create_user(
            name=data["name"],
            email=data["email"],
            password=hash_password(data["password"]),
            phone=data.get("phone"),
            active=True
        )

        role = user_datastore.find_role("Staff")

        if role:
            user_datastore.add_role_to_user(user, role)

        db.session.commit()

        staff = StaffProfile(
            user_id=user.id,
            contact=data.get("phone"),
            status="Active"
        )

        db.session.add(staff)
        db.session.commit()

        return {"message": "Staff Created Successfully"}, 201


class AdminStaffToggleAPI(Resource):
    method_decorators = [roles_required('Admin')]


    # Toggle staff Active/Inactive status
    def put(self, staff_id):

        staff = StaffProfile.query.get(staff_id)

        if not staff:
            return {"message": "Staff not found"}, 404

        if staff.status == "Active":
            staff.status = "Inactive"
        else:
            staff.status = "Active"

        db.session.commit()

        return {"message": f"Staff status updated to {staff.status}"}, 200


class AdminUsersAPI(Resource):
    method_decorators = [roles_required('Admin')]


    # Get all regular users
    def get(self):

        from controllers.models import Role

        user_role = Role.query.filter_by(name="User").first()

        if not user_role:
            return [], 200

        users = user_role.users.all()

        data = []

        for user in users:

            data.append({
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "phone": user.phone,
                "active": user.active
            })

        return data, 200


class AdminUserToggleAPI(Resource):
    method_decorators = [roles_required('Admin')]


    # Toggle user active/deactive status
    def put(self, user_id):

        user = User.query.get(user_id)

        if not user:
            return {"message": "User not found"}, 404

        user.active = not user.active

        db.session.commit()

        status = "Activated" if user.active else "Deactivated"

        return {"message": f"User {status} successfully"}, 200


class AdminBookingsAPI(Resource):
    method_decorators = [roles_required('Admin')]


    # Get all bookings for admin
    def get(self):

        bookings = Booking.query.all()

        data = []

        for booking in bookings:

            data.append({
                "id": booking.id,
                "user_id": booking.user_id,
                "user_name": booking.user.name if booking.user else "Unknown User",
                "trek_id": booking.trek_id,
                "trek_name": booking.trek.name if booking.trek else "Unknown Trek",
                "booking_date": booking.booking_date.strftime("%Y-%m-%d %H:%M:%S") if booking.booking_date else None,
                "status": booking.status,
                "payment_status": booking.payment_status
            })

        return data, 200


# Register Admin APIs
api.add_resource(AdminStaffAPI, "/admin/staff")
api.add_resource(AdminStaffToggleAPI, "/admin/staff/<int:staff_id>/toggle")
api.add_resource(AdminUsersAPI, "/admin/users")
api.add_resource(AdminUserToggleAPI, "/admin/users/<int:user_id>/toggle")
api.add_resource(AdminBookingsAPI, "/admin/bookings")


class ExportAllBookingsAPI(Resource):
    method_decorators = [roles_required('Admin')]


    # Export all bookings across system
    def get(self, admin_user_id):
        from tasks import export_all_bookings_csv
        export_all_bookings_csv.delay(admin_user_id)
        return {"message": "Export task started in background. You will receive a notification with a download link once it is ready."}, 202


api.add_resource(ExportAllBookingsAPI, "/admin/export/bookings/<int:admin_user_id>")