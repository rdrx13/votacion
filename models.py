from extensions import db
from flask_login import UserMixin

class User(UserMixin, db.Model):
    __tablename__ = 'usuario'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "role": self.role
        }


class Provincia(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre_provincia = db.Column(db.String(100), nullable=False)
    numero_municipios = db.Column(db.Integer)
    municipios = db.relationship('Municipio', backref='provincia', lazy=True)

    def to_dict(self, include_municipios=False):
        data = {
            "id": self.id,
            "nombre_provincia": self.nombre_provincia,
            "numero_municipios": self.numero_municipios
        }
        if include_municipios:
            data["municipios"] = [m.to_dict() for m in self.municipios]
        return data


class Municipio(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre_municipio = db.Column(db.String(100), nullable=False)
    numero_recintos = db.Column(db.Integer)
    id_provincia = db.Column(db.Integer, db.ForeignKey('provincia.id'), nullable=False)
    recintos = db.relationship('Recinto', backref='municipio', lazy=True)

    def to_dict(self, include_recintos=False):
        data = {
            "id": self.id,
            "nombre_municipio": self.nombre_municipio,
            "numero_recintos": self.numero_recintos,
            "id_provincia": self.id_provincia
        }
        if include_recintos:
            data["recintos"] = [r.to_dict() for r in self.recintos]
        return data


class Recinto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre_recinto = db.Column(db.String(100), nullable=False)
    numero_mesas = db.Column(db.Integer)
    id_municipio = db.Column(db.Integer, db.ForeignKey('municipio.id'), nullable=False)
    mesas = db.relationship('Mesa', backref='recinto', lazy=True)

    def to_dict(self, include_mesas=False):
        data = {
            "id": self.id,
            "nombre_recinto": self.nombre_recinto,
            "numero_mesas": self.numero_mesas,
            "id_municipio": self.id_municipio
        }
        if include_mesas:
            data["mesas"] = [m.to_dict() for m in self.mesas]
        return data


class Mesa(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    mesa_numero = db.Column(db.Integer)
    personas_habilitadas = db.Column(db.Integer)
    id_recinto = db.Column(db.Integer, db.ForeignKey('recinto.id'), nullable=False)
    acta = db.relationship('Acta', backref='mesa', uselist=False)
    votacion = db.relationship('Votacion', backref='mesa', uselist=False)

    def to_dict(self, include_acta=False, include_votacion=False):
        data = {
            "id": self.id,
            "mesa_numero": self.mesa_numero,
            "personas_habilitadas": self.personas_habilitadas,
            "id_recinto": self.id_recinto
        }
        if include_acta and self.acta:
            data["acta"] = self.acta.to_dict()
        if include_votacion and self.votacion:
            data["votacion"] = self.votacion.to_dict()
        return data


class Acta(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    imagen_acta = db.Column(db.String(200))
    fecha_acta = db.Column(db.String(20))
    id_mesa = db.Column(db.Integer, db.ForeignKey('mesa.id'), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "imagen_acta": self.imagen_acta,
            "fecha_acta": self.fecha_acta,
            "id_mesa": self.id_mesa
        }


class Votacion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    votos_pdc = db.Column(db.Integer, default=0)
    votos_libre = db.Column(db.Integer, default=0)
    votos_nulos = db.Column(db.Integer, default=0)
    votos_blancos = db.Column(db.Integer, default=0)
    imagen_respaldo_acta = db.Column(db.String(200))
    id_mesa = db.Column(db.Integer, db.ForeignKey('mesa.id'), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "votos_pdc": self.votos_pdc,
            "votos_libre": self.votos_libre,
            "votos_nulos": self.votos_nulos,
            "votos_blancos": self.votos_blancos,
            "imagen_respaldo_acta": self.imagen_respaldo_acta,
            "id_mesa": self.id_mesa
        }
