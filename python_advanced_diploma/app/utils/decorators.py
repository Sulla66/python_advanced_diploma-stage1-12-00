from functools import wraps
from flask import jsonify
from app.services.auth import get_user_by_api_key

def api_key_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user = get_user_by_api_key()
        if not user:
            return jsonify({
                "result": False,
                "error_type": "Authentication Error",
                "error_message": "Invalid or missing API key"
            }), 401
        return f(user, *args, **kwargs)
    return decorated_function