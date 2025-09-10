from flask import Flask
from extensions import db, login_manager, socketio
from routes_api import bp as api_bp


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'mi_clave_secreta'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///votacion.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    socketio.init_app(app)

    # Importar blueprints
    from routes_auth import bp as auth_bp
    from routes_api import bp as api_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(api_bp)

    return app

app = create_app()

from models import User


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

if __name__ == "__main__":
    socketio.run(app, debug=True)
