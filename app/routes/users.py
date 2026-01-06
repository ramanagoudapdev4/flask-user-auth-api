from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity, jwt_required

from app.models.user import User
from app.services.user_service import (
    create_user,
    update_user,
    delete_user
)

users_bp = Blueprint("users", __name__, url_prefix="/users")


# =========================
# Helper: Serialize user
# =========================
def serialize_user(user, is_self=False, is_admin=False):
    if is_admin or is_self:
        return {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "role": user.role
        }

    return {
        "id": user.id,
        "name": user.name
    }


# =========================
# GET /users  (ADMIN ONLY)
# =========================
@users_bp.route("", methods=["GET"])
@jwt_required()
def get_users():
    current_user_id = int(get_jwt_identity())
    current_user = User.query.get(current_user_id)

    if current_user.role != "admin":
        return jsonify({"error": "Only admin can view all users"}), 403

    users = User.query.all()
    return jsonify([
        serialize_user(user, is_admin=True)
        for user in users
    ]), 200


# =========================
# POST /users  (ADMIN ONLY)
# =========================
@users_bp.route("", methods=["POST"])
@jwt_required()
def create_user_route():
    current_user_id = int(get_jwt_identity())
    current_user = User.query.get(current_user_id)

    if current_user.role != "admin":
        return jsonify({"error": "Only admin can create users"}), 403

    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400

    name = data.get("name")
    email = data.get("email")

    if not name or not email:
        return jsonify({"error": "name and email are required"}), 400

    result, error = create_user(name, email)

    if error == "DUPLICATE_EMAIL":
        return jsonify({"error": "Email already exists"}), 409

    return jsonify(result), 201


# =========================
# GET /users/<id>
# =========================
@users_bp.route("/<int:user_id>", methods=["GET"])
@jwt_required()
def get_user_route(user_id):
    current_user_id = int(get_jwt_identity())
    current_user = User.query.get(current_user_id)

    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    is_admin = current_user.role == "admin"
    is_self = current_user_id == user_id

    return jsonify(
        serialize_user(user, is_self=is_self, is_admin=is_admin)
    ), 200


# =========================
# PUT /users/<id>
# =========================
@users_bp.route("/<int:user_id>", methods=["PUT"])
@jwt_required()
def update_user_route(user_id):
    current_user_id = int(get_jwt_identity())
    current_user = User.query.get(current_user_id)

    if current_user.role != "admin" and current_user_id != user_id:
        return jsonify({"error": "Unauthorized"}), 403

    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400

    name = data.get("name")
    email = data.get("email")

    if not name and not email:
        return jsonify({"error": "At least one field required"}), 400

    result, error = update_user(user_id, name, email)

    if error == "NOT_FOUND":
        return jsonify({"error": "User not found"}), 404

    if error == "DUPLICATE_EMAIL":
        return jsonify({"error": "Email already exists"}), 409

    return jsonify(result), 200


# =========================
# DELETE /users/<id>
# =========================
@users_bp.route("/<int:user_id>", methods=["DELETE"])
@jwt_required()
def delete_user_route(user_id):
    current_user_id = int(get_jwt_identity())
    current_user = User.query.get(current_user_id)

    if current_user.role != "admin" and current_user_id != user_id:
        return jsonify({"error": "Unauthorized"}), 403

    success = delete_user(user_id)
    if not success:
        return jsonify({"error": "User not found"}), 404

    return jsonify({"message": "User deleted successfully"}), 200


# =========================
# GET /users/me
# =========================
@users_bp.route("/me", methods=["GET"])
@jwt_required()
def my_profile():
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)

    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify(
        serialize_user(user, is_self=True)
    ), 200
