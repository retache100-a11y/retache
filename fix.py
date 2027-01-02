from database import SessionLocal
from models import Notificacion
db = SessionLocal()
ns = db.query(Notificacion).order_by(Notificacion.id.desc()).limit(10).all()
print("Ultimas notificaciones (la mas nueva primero):")
for n in ns:
    destino = f"transportista={n.transportista_id}" if n.transportista_id else f"empresa={n.empresa_id}"
    print(f"  id={n.id} | {destino} | leida={n.leida} | {n.titulo}")