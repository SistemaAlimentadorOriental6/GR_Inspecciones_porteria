from datetime import timedelta
from pathlib import Path
import os
from dotenv import load_dotenv
from flask import Flask
from flask_login import LoginManager

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / '.env')

from config import Config
from .auth import auth_bp
from .models import Usuario, db


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Mantener o sobrescribir valores específicos si es necesario
    app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024
    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=2)

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # Inicializar extensiones
    db.init_app(app)

    # Configurar Flask-Login
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    @login_manager.user_loader
    def load_user(user_id):
        return Usuario.query.get(int(user_id))

    # Exponer la URL del portal en todas las plantillas de Flask
    @app.context_processor
    def inject_portal_url():
        return {
            'reporteador_portal_url': app.config.get(
                'REPORTEADOR_PORTAL_URL',
                'http://127.0.0.1:8000/aplicaciones/'
            )
        }

    # Registrar Blueprints
    app.register_blueprint(auth_bp, url_prefix='/auth')

    from .main import main_bp
    app.register_blueprint(main_bp)

    return app