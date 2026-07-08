from flask_restful import Resource  # type: ignore[import]

from controllers.models import Notification
from controllers.api_config import api


class NotificationAPI(Resource):

    # Get notifications of a user
    def get(self, user_id):

        notifications = Notification.query.filter_by(user_id=user_id).all()

        data = []

        for notification in notifications:
            data.append({
                "id": notification.id,
                "message": notification.message,
                "is_read": notification.is_read,
                "created_at": notification.created_at.strftime("%Y-%m-%d %H:%M:%S") if notification.created_at else None
            })

        return data, 200


# Register API
api.add_resource(NotificationAPI, "/user/notifications/<int:user_id>")