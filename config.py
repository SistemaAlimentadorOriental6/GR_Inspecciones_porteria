import os

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY')
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URI')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'static', 'evidencias')
    
    
    # Cookie de sesión propia de Inspecciones en Flask
    SESSION_COOKIE_NAME = os.environ.get("FLASK_SESSION_COOKIE_NAME", "inspecciones_flask_session")

    # Configuración OIDC (Proveedor: Reporteador SAO6)
    OIDC_CLIENT_ID = os.environ.get("OIDC_CLIENT_ID", "idadministrador")
    OIDC_CLIENT_SECRET = os.environ.get("OIDC_CLIENT_SECRET", "clienteadministrador")
    OIDC_PROVIDER_BASE_URL = os.environ.get("OIDC_PROVIDER_BASE_URL", "http://127.0.0.1:8000/o")
    OIDC_TOKEN_URL = f"{OIDC_PROVIDER_BASE_URL}/token/"
    OIDC_USERINFO_URL = f"{OIDC_PROVIDER_BASE_URL}/userinfo/"
    OIDC_LOGOUT_URL = f"{OIDC_PROVIDER_BASE_URL}/logout/"

    OIDC_REDIRECT_URI = os.environ.get("OIDC_REDIRECT_URI", "http://127.0.0.1:5000/oidc/callback/")
    
    OIDC_POST_LOGOUT_REDIRECT_URI = os.environ.get("OIDC_POST_LOGOUT_REDIRECT_URI", "http://127.0.0.1:8000/usuarios/login/") #"https://reporteador.sao6.com.co/usuarios/login/" ASÍ SE DEBE CONFIGURAR EN PRODUCCIÓN, PERO PARA PRUEBAS LO DEJAMOS LOCAL
     
    REPORTEADOR_PORTAL_URL = os.environ.get("REPORTEADOR_PORTAL_URL", "http://127.0.0.1:8000/usuarios/aplicaciones/")
