from flask import request
from flask_restful import Resource
from flask_security import roles_accepted


from controllers.database import db
from controllers.models import StaffProfile, Trek, Booking
from controllers.api_config import api


class StaffDashboardAPI(Resource):
    method_decorators = [roles_accepted('Admin', 'Staff')]


    # Show all treks assigned to a staff member
    def get(self, staff_id):

        # Try searching by user_id first, then fallback to staff_id
        staff = StaffProfile.query.filter_by(user_id=staff_id).first()
        if not staff:
            staff = StaffProfile.query.get(staff_id)

        # Self-healing: if still not found, check if the user is a Staff user and create profile
        if not staff:
            from controllers.models import User
            user = User.query.get(staff_id)
            if user and any(role.name == "Staff" for role in user.roles):
                staff = StaffProfile(user_id=user.id)
                db.session.add(staff)
                db.session.commit()
            else:
                return {"message": "Staff Not Found"}, 404

        treks = Trek.query.filter_by(staff_id=staff.id).all()

        data = []

        for trek in treks:
            participants = Booking.query.filter_by(trek_id=trek.id).count()

            data.append({
                "id": trek.id,
                "name": trek.name,
                "location": trek.location,
                "available_slots": trek.available_slots,
                "status": trek.status,
                "participants": participants
            })

        return data, 200


class UpdateTrekAPI(Resource):
    method_decorators = [roles_accepted('Admin', 'Staff')]


    # Staff can update slots and trek status
    def put(self, trek_id):

        trek = Trek.query.get(trek_id)

        if not trek:
            return {"message": "Trek Not Found"}, 404

        data = request.get_json()

        user_id = data.get("user_id")
        if not user_id:
            return {"message": "User ID is required"}, 400

        staff = StaffProfile.query.filter_by(user_id=user_id).first()
        if not staff or trek.staff_id != staff.id:
            return {"message": "Access Denied: You are not assigned to this trek"}, 403

        trek.available_slots = data["available_slots"]
        trek.status = data["status"]

        db.session.commit()

        # Clear Redis cache
        from controllers.cache import invalidate_trek_cache
        invalidate_trek_cache()

        return {"message": "Trek Updated Successfully"}, 200


class ParticipantsAPI(Resource):
    method_decorators = [roles_accepted('Admin', 'Staff')]


    # Show all users registered for a trek
    def get(self, trek_id):

        bookings = Booking.query.filter_by(trek_id=trek_id).all()

        data = []

        for booking in bookings:
            data.append({
                "booking_id": booking.id,
                "user_name": booking.user.name if booking.user else "Unknown User",
                "booking_status": booking.status
            })

        return data, 200


# Register APIs
api.add_resource(StaffDashboardAPI, "/staff/<int:staff_id>/treks")
api.add_resource(UpdateTrekAPI, "/staff/trek/<int:trek_id>")
api.add_resource(ParticipantsAPI, "/staff/participants/<int:trek_id>")


class ExportTrekParticipantsAPI(Resource):
    method_decorators = [roles_accepted('Admin', 'Staff')]


    # Export trek participants roster
    def get(self, trek_id, staff_user_id):
        from tasks import export_trek_participants_csv
        export_trek_participants_csv.delay(trek_id, staff_user_id)
        return {"message": "Export task started in background. You will receive a notification with a download link once it is ready."}, 202


api.add_resource(ExportTrekParticipantsAPI, "/staff/export/participants/<int:trek_id>/<int:staff_user_id>")