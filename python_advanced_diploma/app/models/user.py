from app.extensions import db

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    api_key = db.Column(db.String(255), unique=True, nullable=True)

    # Связи (пока не используются, но будут на следующих этапах)
#    tweets = db.relationship('Tweet', backref='author', lazy=True)
#    likes = db.relationship('Like', backref='user', lazy=True)
#    following = db.relationship('Follow', foreign_keys='Follow.follower_id', backref='follower', lazy=True)
#    followers = db.relationship('Follow', foreign_keys='Follow.followed_id', backref='followed', lazy=True)

    def __repr__(self):
        return f'<User {self.username}>'
