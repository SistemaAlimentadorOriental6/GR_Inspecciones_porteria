from flask import Blueprint, render_template, request, redirect, flash, url_for
from flask_login import login_user, logout_user, login_required
from app.models import Usuario
from passlib.hash import django_pbkdf2_sha256
from flask import session

auth_bp = Blueprint('auth', __name__, template_folder='templates/auth')



@auth_bp.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = Usuario.query.filter_by(username=username).first()

        if user and django_pbkdf2_sha256.verify(password, user.password):
            login_user(user)
            session.permanent = True
            return redirect(url_for('main.upload_files'))
        flash('Credenciales incorrectas', 'danger')

    return render_template('sorteo/inicioSesion.html')




@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))
