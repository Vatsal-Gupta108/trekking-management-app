from flask import request
from flask_restful import Resource
from flask_security import auth_required


from controllers.database import db
from controllers.models import Trek, Booking, User
from controllers.api_config import api
import csv
import io
from flask import make_response
from controllers.cache import cache
import json
import threading

booking_lock = threading.Lock()



class TrekListAPI(Resource):
    method_decorators = [auth_required('token')]


    # Show all open treks
    def get(self):

        # Check Redis Cache
        cached_data = None
        try:
            cached_data = cache.get("open_treks")
        except Exception as e:
            print("Redis Connection Error, loading from DB:", e)

        if cached_data:

            print("Treks Loaded From Redis Cache")

            return json.loads(cached_data), 200

        print("Treks Loaded From Database")

        treks = Trek.query.filter_by(status="Open").all()

        data = []

        for trek in treks:

            data.append({

                "id": trek.id,
                "name": trek.name,
                "location": trek.location,
                "difficulty": trek.difficulty,
                "duration": trek.duration,
                "price": trek.price,
                "available_slots": trek.available_slots

            })

        # Store data in Redis for 5 minutes
        try:
            cache.set(

                "open_treks",

                json.dumps(data),

                ex=300

            )
        except Exception as e:
            print("Failed to save to Redis cache:", e)

        return data, 200


class BookTrekAPI(Resource):
    method_decorators = [auth_required('token')]


    # Book a trek
    def post(self):

        with booking_lock:
            data = request.get_json()

            trek = Trek.query.get(data["trek_id"])

            if not trek:
                return {"message": "Trek Not Found"}, 404

            if trek.status != "Open":
                return {"message": "Booking Closed"}, 400

            if trek.available_slots <= 0:
                return {"message": "No Slots Available"}, 400

            # Prevent duplicate bookings
            existing_booking = Booking.query.filter_by(
                user_id=data["user_id"],
                trek_id=data["trek_id"],
                status="Booked"
            ).first()

            if existing_booking:
                return {"message": "You have already booked this trek."}, 400

            booking = Booking(
                user_id=data["user_id"],
                trek_id=data["trek_id"]
            )

            trek.available_slots -= 1

            db.session.add(booking)
            db.session.commit()
            # Clear Redis cache
            from controllers.cache import invalidate_trek_cache
            invalidate_trek_cache()

            return {"message": "Booking Successful"}, 201
    
class UserProfileAPI(Resource):
    method_decorators = [auth_required('token')]


    # Get user profile
    def get(self, user_id):

        user = User.query.get(user_id)

        if not user:
            return {"message": "User Not Found"}, 404

        return {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "phone": user.phone
        }, 200

    # Update user profile
    def put(self, user_id):

        user = User.query.get(user_id)

        if not user:
            return {"message": "User Not Found"}, 404

        data = request.get_json()

        user.name = data.get("name", user.name)
        user.email = data.get("email", user.email)
        user.phone = data.get("phone", user.phone)

        db.session.commit()

        return {
            "message": "Profile Updated Successfully"
        }, 200    


class ExportBookingAPI(Resource):
    method_decorators = [auth_required('token')]


    # Export booking history
    def get(self, user_id):

        from tasks import export_bookings_csv
        export_bookings_csv.delay(user_id)

        return {"message": "Export task started in background. You will receive a notification with a download link once it is ready."}, 202









class BookingHistoryAPI(Resource):
    method_decorators = [auth_required('token')]


    # Show booking history
    def get(self, user_id):

        bookings = Booking.query.filter_by(user_id=user_id).all()

        data = []

        for booking in bookings:
            data.append({
                "booking_id": booking.id,
                "trek_id": booking.trek_id,
                "trek": booking.trek.name if booking.trek else "Unknown Trek",
                "location": booking.trek.location if booking.trek else "Unknown Location",
                "status": booking.status
            })

        return data, 200


# Register APIs
api.add_resource(TrekListAPI, "/user/treks")
api.add_resource(BookTrekAPI, "/user/book")
api.add_resource(BookingHistoryAPI, "/user/history/<int:user_id>")
api.add_resource(ExportBookingAPI, "/user/export/<int:user_id>")
api.add_resource(UserProfileAPI, "/user/profile/<int:user_id>")