from flask import Blueprint, jsonify
from app.utils.decorators import api_key_required
from app.models.user import User

users_bp = Blueprint('users', __name__)


@users_bp.route('/users/<int:user_id>', methods=['GET'])
@api_key_required
def get_user_by_id(current_user, user_id):
    """Получить пользователя по ID"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({
            "result": False,
            "error_type": "Not Found",
            "error_message": f"User with id {user_id} not found"
        }), 404

    return jsonify({
        "result": True,
        "user": {
            "id": user.id,
            "name": user.username
        }
    })


@users_bp.route('/users/me', methods=['GET'])
@api_key_required
def get_current_user(current_user):
    """Получить текущего пользователя"""
    return jsonify({
        "result": True,
        "user": {
            "id": current_user.id,
            "name": current_user.username
        }
    })