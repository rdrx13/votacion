from app import app, db
from models import Provincia, Municipio, Recinto, Mesa, Votacion

with app.app_context():
    # Crear una provincia
    p = Provincia(nombre_provincia="Provincia 1", numero_municipios=1)
    db.session.add(p)
    db.session.commit()

    # Crear municipio
    m = Municipio(nombre_municipio="Municipio 1", numero_recintos=1, provincia=p)
    db.session.add(m)
    db.session.commit()

    # Crear recinto
    r = Recinto(nombre_recinto="Recinto 1", numero_mesas=2, municipio=m)
    db.session.add(r)
    db.session.commit()

    # Crear mesas y votaciones
    for i in range(1, 3):
        mesa = Mesa(mesa_numero=i, personas_habilitadas=100, recinto=r)
        db.session.add(mesa)
        db.session.commit()

        vot = Votacion(votos_pdc=10*i, votos_libre=15*i, votos_nulos=2, votos_blancos=1, mesa=mesa)
        db.session.add(vot)
        db.session.commit()

    print("✅ Datos de prueba creados")
