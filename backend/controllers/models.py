from datetime import datetime
import uuid

from controllers.database import db
from flask_security import UserMixin, RoleMixin


class User(db.Model, UserMixin):

    # Unique id for every user
    id = db.Column(db.Integer, primary_key=True)

    # Basic details
    name = db.Column(db.String(100), nullable=False)

    # Email used for login
    email = db.Column(db.String(120), unique=True, nullable=False)

    # Password stored after hashing
    password = db.Column(db.String(255), nullable=False)

    # Optional contact number
    phone = db.Column(db.String(15))

    # True means user can login
    active = db.Column(db.Boolean, default=True)

    # Account creation time
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Required by Flask Security
    fs_uniquifier = db.Column(
        db.String(255),
        unique=True,
        nullable=False,
        default=lambda: str(uuid.uuid4())
    )

    fs_token_uniquifier = db.Column(
        db.String(255),
        unique=True
    )

    # Connect user with roles
    roles = db.relationship(
        "Role",
        secondary="user_roles",
        backref=db.backref("users", lazy="dynamic")
    )

    # User bookings
    bookings = db.relationship("Booking", backref="user", lazy=True)


class Role(db.Model, RoleMixin):

    # Role id
    id = db.Column(db.Integer, primary_key=True)

    # Admin / Staff / User
    name = db.Column(db.String(50), unique=True, nullable=False)

    # Small description
    description = db.Column(db.String(200))


class UserRoles(db.Model):

    __tablename__ = "user_roles"

    id = db.Column(db.Integer, primary_key=True)

    # Connected user
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))

    # Connected role
    role_id = db.Column(db.Integer, db.ForeignKey("role.id"))


class Trek(db.Model):

    # Trek id
    id = db.Column(db.Integer, primary_key=True)

    # Trek details
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    difficulty = db.Column(db.String(20), nullable=False)
    duration = db.Column(db.Integer, nullable=False)
    # Trek price
    price = db.Column(db.Integer, nullable=False)

    # Booking information
    available_slots = db.Column(db.Integer, nullable=False)

    # Staff assigned by admin
    staff_id = db.Column(db.Integer, db.ForeignKey("staff_profile.id"))

    # Pending / Open / Closed / Completed
    status = db.Column(db.String(30), default="Pending")

    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)

    # Optional description
    description = db.Column(db.Text)

    # All bookings of this trek
    bookings = db.relationship("Booking", backref="trek", lazy=True)


class StaffProfile(db.Model):

    # Staff profile id
    id = db.Column(db.Integer, primary_key=True)

    # Link with user table
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), unique=True)

    # Contact details
    contact = db.Column(db.String(15))

    # Active / Inactive
    status = db.Column(db.String(20), default="Active")

    # Assigned treks
    treks = db.relationship("Trek", backref="staff", lazy=True)


class Booking(db.Model):

    # Booking id
    id = db.Column(db.Integer, primary_key=True)

    # User who booked
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))

    # Trek booked
    trek_id = db.Column(db.Integer, db.ForeignKey("trek.id"))

    # Booking date
    booking_date = db.Column(db.DateTime, default=datetime.utcnow)

    # Booked / Cancelled / Completed
    status = db.Column(db.String(20), default="Booked")

    # Optional payment status
    payment_status = db.Column(db.String(20), default="Pending")


class Notification(db.Model):

    # Notification id
    id = db.Column(db.Integer, primary_key=True)

    # Receiver
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))

    # Notification message
    message = db.Column(db.Text)

    # Seen or not
    is_read = db.Column(db.Boolean, default=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class ActivityLog(db.Model):

    # Log id
    id = db.Column(db.Integer, primary_key=True)

    # User who performed action
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))

    # Action details
    action = db.Column(db.String(255))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)