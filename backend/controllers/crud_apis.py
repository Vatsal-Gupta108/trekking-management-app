from flask import request
from flask_restful import Resource
from flask_security import auth_required, roles_required, roles_accepted


from controllers.database import db
from controllers.models import Trek
from controllers.api_config import api


class TrekAPI(Resource):
    method_decorators = {
        'get': [auth_required('token')],
        'post': [roles_required('Admin')]
    }


    # Get all treks
    def get(self):

        try:
            from controllers.cache import cache
            import json
            cached_data = cache.get("all_treks")
            if cached_data:
                print("All Treks Loaded From Redis Cache")
                return json.loads(cached_data), 200
        except Exception as e:
            print("Failed to load from cache:", e)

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
                "description": trek.description
            })

        try:
            from controllers.cache import cache
            import json
            cache.set("all_treks", json.dumps(data), ex=300)
        except Exception as e:
            print("Failed to save to cache:", e)

        return data, 200

    # Add new trek
    def post(self):

        data = request.get_json()

        from datetime import datetime

        start_date = None
        if data.get("start_date"):
            try:
                start_date = datetime.strptime(data["start_date"], "%Y-%m-%d").date()
            except ValueError:
                pass

        end_date = None
        if data.get("end_date"):
            try:
                end_date = datetime.strptime(data["end_date"], "%Y-%m-%d").date()
            except ValueError:
                pass

        trek = Trek(
            name=data["name"],
            location=data["location"],
            difficulty=data["difficulty"],
            duration=data["duration"],
            price=data["price"],
            available_slots=data["available_slots"],
            start_date=start_date,
            end_date=end_date,
            description=data.get("description")
        )

        db.session.add(trek)
        db.session.commit()

        # Clear Redis cache
        from controllers.cache import invalidate_trek_cache
        invalidate_trek_cache()

        return {"message": "Trek Added Successfully"}, 201


class TrekByIdAPI(Resource):
    method_decorators = {
        'put': [roles_accepted('Admin', 'Staff')],
        'delete': [roles_required('Admin')]
    }


    # Update trek
    def put(self, trek_id):

        trek = Trek.query.get(trek_id)

        if not trek:
            return {"message": "Trek Not Found"}, 404

        data = request.get_json()

        trek.name = data["name"]
        trek.location = data["location"]
        trek.difficulty = data["difficulty"]
        trek.duration = data["duration"]
        trek.price = data.get("price", trek.price)
        trek.available_slots = data["available_slots"]
        trek.status = data["status"]
        trek.description = data.get("description", trek.description)

        db.session.commit()

        # Clear Redis cache
        from controllers.cache import invalidate_trek_cache
        invalidate_trek_cache()

        return {"message": "Trek Updated Successfully"}, 200

    # Delete trek
    def delete(self, trek_id):

        trek = Trek.query.get(trek_id)

        if not trek:
            return {"message": "Trek Not Found"}, 404

        db.session.delete(trek)
        db.session.commit()

        # Clear Redis cache
        from controllers.cache import invalidate_trek_cache
        invalidate_trek_cache()

        return {"message": "Trek Deleted Successfully"}, 200


# Register APIs
api.add_resource(TrekAPI, "/treks")
api.add_resource(TrekByIdAPI, "/treks/<int:trek_id>")