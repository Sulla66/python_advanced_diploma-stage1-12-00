from app import create_app
from app.models.user import User
from app.extensions import db

app = create_app()

with app.app_context():
    # Создаем тестовых пользователей
    users = [
        User(username='user1', api_key='test_key_user_1'),
        User(username='user2', api_key='test_key_user_2'),
        User(username='user3', api_key='test_key_user_3'),
    ]

    db.session.add_all(users)
    db.session.commit()
    print("Test users created successfully!")