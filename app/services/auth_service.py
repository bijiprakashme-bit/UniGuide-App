"""Auth service: password hashing, login, registration, audit logging, and notification helpers."""
from typing import Optional
from app.extensions import db
from app.models.user import User
from app.models.profile import Profile
from app.models.audit import AuditLog
from app.models.notification import Notification


def register_user(
    email: str,
    password: str,
    display_name: str,
    university: Optional[str] = None,
    city: str = 'Newcastle',
) -> User:
    """Create a new student user with a profile."""
    user = User(email=email.lower().strip(), role='student')
    user.set_password(password)
    db.session.add(user)
    db.session.flush()

    profile = Profile(
        user_id=user.id,
        display_name=display_name.strip(),
        university=university.strip() if university else None,
        city=city,
    )
    db.session.add(profile)
    db.session.commit()
    return user


def get_user_by_email(email: str) -> Optional[User]:
    """Return User by email or None."""
    if not email:
        return None
    return db.session.query(User).filter_by(email=email.lower().strip()).first()


def log_audit(
    user_id: Optional[int],
    action: str,
    resource_type: Optional[str] = None,
    resource_id: Optional[int] = None,
    ip: Optional[str] = None,
) -> AuditLog:
    """Create and commit an AuditLog entry."""
    entry = AuditLog(
        user_id=user_id,
        action=action,
        resource_type=resource_type,
        resource_id=resource_id,
        ip_address=ip,
    )
    db.session.add(entry)
    db.session.commit()
    return entry


def get_unread_notification_count(user_id: int) -> int:
    """Return count of unread notifications for a user."""
    return (
        db.session.query(Notification)
        .filter_by(user_id=user_id, is_read=False)
        .count()
    )
