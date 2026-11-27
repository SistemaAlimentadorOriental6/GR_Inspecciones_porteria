import os
import uuid
from datetime import datetime
from urllib.parse import urlencode

import pyodbc
import requests
from flask import Blueprint, current_app, flash, redirect, render_template, request, session, url_for
from flask_login import current_user, login_required, login_user
from werkzeug.utils import secure_filename

from .models import db, RegistrosSorteo
from app.models import Usuario

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return redirect(url_for('auth.login'))

@main_bp.route('/formulario', methods=['GET', 'POST'])
@login_required
def upload_files():
    if request.method == 'POST':
        cedula = request.form.get('cedula', '').strip()
        nombre = request.form.get('nombre', '').strip()
        cargo = request.form.get('cargo', '').strip()
        fecha = request.form.get('fecha', '')
        hora = request.form.get('hora', '')
        observaciones = request.form.get('observaciones', '').strip() or "Ninguna"

        try:
            fecha_obj = datetime.strptime(fecha, "%Y-%m-%d").date()
            hora_obj = datetime.strptime(hora, "%H:%M").time()
        except ValueError:
            flash("Formato de fecha u hora incorrecto.", 'danger')
            return redirect(request.url)

        imagen = request.files.get('imagen')
        current_app.logger.info(f'Imagen recibida: {imagen.filename if imagen else "Ninguna"}')
        ruta_imagen = None
        
        if imagen and imagen.filename != '':
            filename = secure_filename(imagen.filename)
            extension = os.path.splitext(filename)[1]
            nombre_archivo = f"{uuid.uuid4().hex}{extension}"

            ruta_absoluta = os.path.join(current_app.root_path, current_app.config['UPLOAD_FOLDER'], nombre_archivo)
            ruta_relativa = os.path.join('evidencias', nombre_archivo).replace('\\', '/')

            imagen.save(ruta_absoluta)
            ruta_imagen = ruta_relativa

        nuevo = RegistrosSorteo(
            cedula=cedula,
            nombre=nombre,
            cargo=cargo,
            fecha=fecha_obj,
            hora=hora_obj,
            observaciones=observaciones,
            ruta_imagen=ruta_imagen,
            vigilante_id=current_user.id
        )

        db.session.add(nuevo)
        db.session.commit()
        flash('Registro exitoso.', 'success')
        return redirect(url_for('main.upload_files'))

    return render_template('sorteo/formulario.html')



@main_bp.route('/buscar_persona', methods=['POST'])
@login_required
def buscar_persona():
    cedula = request.form.get('cedula', '').strip()
    try:
        conn = pyodbc.connect(
            f"DRIVER={{{os.environ.get('DRIVER')}}};"
            f"SERVER={os.environ.get('HOST_SQL')};"
            f"DATABASE={os.environ.get('NAME_SQL')};"
            f"UID={os.environ.get('USER_SQL')};"
            f"PWD={os.environ.get('PASSWORD_SQL')};"
        )
        cursor = conn.cursor()
        cursor.execute(
            "SELECT f200_razon_social, C0763_DESCRIPCION "
            "FROM BI_W0550 "
            "WHERE F200_ID = ? AND T19_C0006_DESCRIPCION = 'Activo'",
            (cedula,)
        )
        row = cursor.fetchone()
        if row:
            return {"nombre": row[0], "cargo": row[1]}
        return {"error": "No se encontró persona con esta cédula."}
    except Exception as e:
        current_app.logger.error(f"Error en buscar_persona: {e}")
        return {"error": "Error interno del servidor"}


@main_bp.route('/listado')
@login_required
def listado():
    page = request.args.get('page', 1, type=int)
    per_page = 30
    paginated_registros = RegistrosSorteo.query.order_by(RegistrosSorteo.id.desc()).paginate(page=page, per_page=per_page)
    return render_template('sorteo/listado.html', listado=paginated_registros)





@main_bp.route('/oidc/callback/', methods=['GET'])
def oidc_callback():
    code = request.args.get('code')
    if not code:
        flash("Falta el código de autorización OIDC.", "danger")
        return redirect(url_for('auth.login'))

    token_resp = requests.post(
        current_app.config["OIDC_TOKEN_URL"],
        data={
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": current_app.config["OIDC_REDIRECT_URI"],
            "client_id": current_app.config["OIDC_CLIENT_ID"],
            "client_secret": current_app.config["OIDC_CLIENT_SECRET"],
        },
        timeout=10,
    )

    if token_resp.status_code != 200:
        current_app.logger.error(f"Error token OIDC en Flask: {token_resp.text}")
        flash("No se pudo validar la sesión con Reporteador.", "danger")
        return redirect(url_for('auth.login'))

    access_token = token_resp.json().get("access_token")

    userinfo_resp = requests.get(
        current_app.config["OIDC_USERINFO_URL"],
        headers={"Authorization": f"Bearer {access_token}"},
        timeout=10,
    )

    if userinfo_resp.status_code != 200:
        current_app.logger.error(f"Error userinfo OIDC en Flask: {userinfo_resp.text}")
        flash("No se pudo obtener la información del usuario.", "danger")
        return redirect(url_for('auth.login'))

    userinfo = userinfo_resp.json()
    username = userinfo.get("preferred_username") or userinfo.get("sub")
    email = userinfo.get("email")

    user = None
    if username:
        user = Usuario.query.filter_by(username=username).first()
    if not user and email and hasattr(Usuario, "email"):
        user = Usuario.query.filter_by(email=email).first()

    if not user:
        flash("Tu usuario no está habilitado en Inspecciones.", "danger")
        return redirect(url_for('auth.login'))

    login_user(user)
    session.permanent = True
    return redirect(url_for('main.upload_files'))
