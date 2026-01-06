from sqlalchemy.exc import IntegrityError
from app.models.user import User
from app.extensions import db


# CREATE
def create_user(name, email):
    try:
        user = User(name=name, email=email)
        db.session.add(user)
        db.session.commit()

        return {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }, None

    except IntegrityError:
        db.session.rollback()
        return None, "DUPLICATE_EMAIL"

    except Exception:
        db.session.rollback()
        return None, "UNKNOWN_ERROR"


# READ ALL
def get_all_users(page=1, limit=10):
    # 1️⃣ Normalize inputs
    page = max(page, 1)
    limit = max(limit, 1)

    # 2️⃣ Calculate offset
    offset = (page - 1) * limit

    # 3️⃣ Query with pagination
    users = (
        User.query
        .offset(offset)
        .limit(limit)
        .all()
    )

    # 4️⃣ Total count (for frontend)
    total = User.query.count()

    # 5️⃣ Return structured response
    return {
        "page": page,
        "limit": limit,
        "total": total,
        "users": [
            {
                "id": user.id,
                "name": user.name,
                "email": user.email
            }
            for user in users
        ]
    }


# READ ONE
def get_user_by_id(user_id):
    user = User.query.get(user_id)

    if not user:
        return None

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email
    }


# UPDATE
def update_user(user_id, name=None, email=None):
    user = User.query.get(user_id)

    if not user:
        return None, "NOT_FOUND"

    if name:
        user.name = name
    if email:
        user.email = email

    try:
        db.session.commit()

        return {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }, None

    except IntegrityError:
        db.session.rollback()
        return None, "DUPLICATE_EMAIL"

    except Exception:
        db.session.rollback()
        return None, "UNKNOWN_ERROR"


# DELETE
def delete_user(user_id):
    user = User.query.get(user_id)

    if not user:
        return False

    db.session.delete(user)
    db.session.commit()

    return True
