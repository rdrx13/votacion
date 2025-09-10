from flask import Blueprint, jsonify, request
from extensions import db
from models import Provincia, Municipio, Recinto, Mesa, Acta, Votacion

# Definir Blueprint para las rutas API
bp = Blueprint("api", __name__)

# -------------------------------
# Provincias
# -------------------------------
@bp.route("/api/provincias")
def get_provincias():
    provincias = Provincia.query.all()
    return jsonify([p.to_dict(include_municipios=True) for p in provincias])


# -------------------------------
# Municipios
# -------------------------------
@bp.route("/api/municipios")
def get_municipios():
    municipios = Municipio.query.all()
    return jsonify([m.to_dict(include_recintos=True) for m in municipios])


# -------------------------------
# Recintos
# -------------------------------
@bp.route("/api/recintos")
def get_recintos():
    recintos = Recinto.query.all()
    return jsonify([r.to_dict(include_mesas=True) for r in recintos])


# -------------------------------
# Mesas
# -------------------------------
@bp.route("/api/mesas")
def get_mesas():
    mesas = Mesa.query.all()
    return jsonify([m.to_dict(include_acta=True, include_votacion=True) for m in mesas])


# -------------------------------
# Registrar votación en una mesa
# -------------------------------
@bp.route("/api/mesas/<int:mesa_id>/votacion", methods=["POST"])
def registrar_votacion(mesa_id):
    mesa = Mesa.query.get_or_404(mesa_id)
    data = request.json

    if not mesa.votacion:
        votacion = Votacion(
            votos_pdc=data.get("votos_pdc", 0),
            votos_libre=data.get("votos_libre", 0),
            votos_nulos=data.get("votos_nulos", 0),
            votos_blancos=data.get("votos_blancos", 0),
            imagen_respaldo_acta=data.get("imagen_respaldo_acta", None),
            id_mesa=mesa.id
        )
        db.session.add(votacion)
    else:
        mesa.votacion.votos_pdc = data.get("votos_pdc", mesa.votacion.votos_pdc)
        mesa.votacion.votos_libre = data.get("votos_libre", mesa.votacion.votos_libre)
        mesa.votacion.votos_nulos = data.get("votos_nulos", mesa.votacion.votos_nulos)
        mesa.votacion.votos_blancos = data.get("votos_blancos", mesa.votacion.votos_blancos)
        mesa.votacion.imagen_respaldo_acta = data.get("imagen_respaldo_acta", mesa.votacion.imagen_respaldo_acta)

    db.session.commit()
    return jsonify({"mensaje": "✅ Votación registrada con éxito", "mesa": mesa.to_dict(include_votacion=True)})


# -------------------------------
# Actas
# -------------------------------
@bp.route("/api/mesas/<int:mesa_id>/acta", methods=["POST"])
def registrar_acta(mesa_id):
    mesa = Mesa.query.get_or_404(mesa_id)
    data = request.json

    if not mesa.acta:
        acta = Acta(
            imagen_acta=data.get("imagen_acta", None),
            fecha_acta=data.get("fecha_acta", None),
            id_mesa=mesa.id
        )
        db.session.add(acta)
    else:
        mesa.acta.imagen_acta = data.get("imagen_acta", mesa.acta.imagen_acta)
        mesa.acta.fecha_acta = data.get("fecha_acta", mesa.acta.fecha_acta)

    db.session.commit()
    return jsonify({"mensaje": "✅ Acta registrada con éxito", "mesa": mesa.to_dict(include_acta=True)})
