from flask import request
from flask_restful import Resource

from controllers.models import Trek
from controllers.api_config import api


class SearchTrekAPI(Resource):

    # Search treks by location, difficulty or status
    def get(self):

        location = request.args.get("location") or ""
        difficulty = request.args.get("difficulty") or ""
        status = request.args.get("status") or ""

        cache_key = f"search:{location}:{difficulty}:{status}"

        try:
            from controllers.cache import cache
            import json
            cached_data = cache.get(cache_key)
            if cached_data:
                print("Search Results Loaded From Redis Cache")
                return json.loads(cached_data), 200
        except Exception as e:
            print("Failed to load search results from Redis cache:", e)

        query = Trek.query

        if location:
            query = query.filter(Trek.location.ilike(f"%{location}%"))

        if difficulty:
            query = query.filter_by(difficulty=difficulty)

        if status:
            query = query.filter_by(status=status)

        treks = query.all()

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
                "status": trek.status
            })

        try:
            from controllers.cache import cache
            import json
            cache.set(cache_key, json.dumps(data), ex=300)
        except Exception as e:
            print("Failed to save search results to Redis cache:", e)

        return data, 200


class AdminSearchAPI(Resource):

    # Search users or staff members (Admin only)
    def get(self):
        search_type = request.args.get("type")
        query_str = request.args.get("query") or ""

        if search_type == "users":
            from controllers.models import Role, User
            user_role = Role.query.filter_by(name="User").first()
            if not user_role:
                return [], 200
            # Retrieve users matching query in name or email
            users = user_role.users.filter(
                (User.name.ilike(f"%{query_str}%")) | (User.email.ilike(f"%{query_str}%"))
            ).all()
            data = []
            for u in users:
                data.append({
                    "id": u.id,
                    "name": u.name,
                    "email": u.email,
                    "phone": u.phone,
                    "active": u.active
                })
            return data, 200

        elif search_type == "staff":
            from controllers.models import Role, User, StaffProfile
            staff_role = Role.query.filter_by(name="Staff").first()
            if not staff_role:
                return [], 200
            # Retrieve staff matching query in name or email
            staff = staff_role.users.filter(
                (User.name.ilike(f"%{query_str}%")) | (User.email.ilike(f"%{query_str}%"))
            ).all()
            data = []
            for u in staff:
                sp = StaffProfile.query.filter_by(user_id=u.id).first()
                data.append({
                    "id": sp.id if sp else u.id,
                    "user_id": u.id,
                    "name": u.name,
                    "email": u.email,
                    "phone": u.phone,
                    "status": sp.status if sp else "Active"
                })
            return data, 200

        return {"message": "Invalid search type"}, 400


# Register API
api.add_resource(SearchTrekAPI, "/search")
api.add_resource(AdminSearchAPI, "/admin/search")