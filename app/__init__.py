from flask import Flask
import os

from app.extensions import db
from app.extensions import jwt


def create_app():
    app = Flask(__name__)

    # ✅ ENSURE instance folder exists
    os.makedirs(app.instance_path, exist_ok=True)

    # ✅ Database config
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        "sqlite:///" + os.path.join(app.instance_path, "db.sqlite3")
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # ✅ JWT config
    app.config["JWT_SECRET_KEY"] = "super-secret-key-change-later"
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = 3600  # 1 hour

    # ✅ Initialize extensions (ONLY ONCE)
    db.init_app(app)
    jwt.init_app(app)

    # ✅ Force model loading
    from app.models.user import User

    # ✅ Create tables
    with app.app_context():
        db.create_all()

    # ✅ Register blueprints
    from app.routes.users import users_bp
    from app.routes.auth import auth_bp

    app.register_blueprint(users_bp)
    app.register_blueprint(auth_bp)

    return app



