import sqlite3

from flask import Blueprint, jsonify, request

from app.models.user import (
    create_user,
    delete_user,
    get_all_users,
    get_user_by_id,
    serialize_user,
    update_user,
)
from app.utils.responses import error_response

user_bp = Blueprint("user", __name__, url_prefix="/users")


@user_bp.route("", methods=["GET"])
def list_users():
    users = get_all_users()
    return jsonify([serialize_user(user) for user in users]), 200


@user_bp.route("/<int:user_id>", methods=["GET"])
def get_single_user(user_id):
    user = get_user_by_id(user_id)
    if user is None:
        return error_response("Usuario no encontrado", 404)

    return jsonify(serialize_user(user)), 200


@user_bp.route("", methods=["POST"])
def create_user_endpoint():
    data = request.get_json(silent=True)
    if data is None:
        return error_response("Debes enviar un JSON valido", 400)

    required_fields = ["username", "email", "password"]
    missing_fields = [field for field in required_fields if not data.get(field)]
    if missing_fields:
        return error_response(
            f"Faltan campos requeridos: {', '.join(missing_fields)}",
            400,
        )

    try:
        user = create_user(data["username"], data["email"], data["password"])
    except sqlite3.IntegrityError:
        return error_response("El email ya existe", 409)

    return jsonify(serialize_user(user)), 201


@user_bp.route("/<int:user_id>", methods=["PUT"])
def update_user_endpoint(user_id):
    user = get_user_by_id(user_id)
    if user is None:
        return error_response("Usuario no encontrado", 404)

    data = request.get_json(silent=True)
    if data is None:
        return error_response("Debes enviar un JSON valido", 400)

    username = data.get("username", user["username"])
    email = data.get("email", user["email"])
    password = data.get("password", user["password"])

    try:
        updated_user = update_user(user_id, username, email, password)
    except sqlite3.IntegrityError:
        return error_response("El email ya existe", 409)

    return jsonify(serialize_user(updated_user)), 200


@user_bp.route("/<int:user_id>", methods=["DELETE"])
def delete_user_endpoint(user_id):
    user = get_user_by_id(user_id)
    if user is None:
        return error_response("Usuario no encontrado", 404)

    delete_user(user_id)
    return jsonify({"message": "Usuario eliminado correctamente"}), 200
