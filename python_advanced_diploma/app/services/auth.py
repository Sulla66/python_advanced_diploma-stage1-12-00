from flask import request
from app.models.user import User

def get_user_by_api_key():
    api_key = request.headers.get('api-key')
    if not api_key:
        return None
    return User.query.filter_by(api_key=api_key).first()