from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()    

class Usuario(db.Model, UserMixin):
    __tablename__ = 'auth_user'  

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), nullable=False, unique=True)
    password = db.Column(db.String(128), nullable=False)  
    first_name = db.Column(db.String(30))
    is_active = db.Column(db.Boolean, default=True)
    
    def check_password(self, password):
        return check_password_hash(self.password, password)
    


class RegistrosSorteo(db.Model):
    __tablename__ = 'registros_sorteo'

    id = db.Column(db.Integer, primary_key=True)
    cedula = db.Column(db.String(20), nullable=False)
    nombre = db.Column(db.String(100), nullable=False)
    cargo = db.Column(db.String(100), nullable=False)
    fecha = db.Column(db.Date, nullable=False)
    hora = db.Column(db.Time, nullable=False)
    observaciones = db.Column(db.String(500), nullable=True)
    ruta_imagen = db.Column(db.String(255))
    vigilante_id = db.Column(
        db.Integer, 
        db.ForeignKey('auth_user.id', ondelete='CASCADE'),
        nullable=False
    )
    vigilante = db.relationship('Usuario', backref='registros')

    