from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash
from werkzeug.utils import secure_filename
import os

from extensions import db
from models import User, Mesa, Recinto, Votacion

bp = Blueprint('auth', __name__)

UPLOAD_FOLDER = 'static/actas'
ALLOWED_EXTENSIONS = {'png','jpg','jpeg','pdf'}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.',1)[1].lower() in ALLOWED_EXTENSIONS

@bp.route('/login', methods=['GET','POST'])
def login():
    if request.method=='POST':
        username=request.form['username'].strip()
        password=request.form['password'].strip()
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('auth.admin'))
        else:
            flash("Usuario o contraseña incorrectos", "danger")
            return redirect(url_for('auth.login'))
    return render_template('login.html')

@bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))

@bp.route('/admin')
@login_required
def admin():
    recintos = Recinto.query.all()
    mesas = Mesa.query.all()
    return render_template('admin.html', user=current_user, recintos=recintos, mesas=mesas)

@bp.route('/registrar_votacion', methods=['GET','POST'])
@login_required
def registrar_votacion():
    recintos = Recinto.query.all()
    if request.method=='POST':
        recinto_id = request.form.get('recinto')
        mesa_id = request.form.get('mesa')
        votos_pdc = int(request.form.get('votos_pdc',0))
        votos_libre = int(request.form.get('votos_libre',0))
        votos_nulos = int(request.form.get('votos_nulos',0))
        votos_blancos = int(request.form.get('votos_blancos',0))
        acta_file = request.files.get('imagen_acta')

        mesa = Mesa.query.get(mesa_id)
        acta_filename = None
        if acta_file and allowed_file(acta_file.filename):
            filename = secure_filename(acta_file.filename)
            acta_file.save(os.path.join(UPLOAD_FOLDER, filename))
            acta_filename = filename

        votacion = Votacion(
            votos_pdc=votos_pdc,
            votos_libre=votos_libre,
            votos_nulos=votos_nulos,
            votos_blancos=votos_blancos,
            imagen_respaldo_acta=acta_filename,
            mesa=mesa
        )
        db.session.add(votacion)
        db.session.commit()
        flash("Votación registrada correctamente ✅","success")
        return redirect(url_for('auth.registrar_votacion'))

    return render_template('registrar_votacion.html', recintos=recintos)
