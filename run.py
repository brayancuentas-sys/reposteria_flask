from app import create_app
from app.extensions import db
from app.models import User

app = create_app()

def crear_admin():
    """Crear usuario admin si no existe"""
    with app.app_context():
        db.create_all()
        
        admin = User.query.filter_by(username="admin").first()
        if not admin:
            admin = User(username="admin", role="admin")
            admin.set_password("1234")
            db.session.add(admin)
            db.session.commit()
            print("✓ Usuario admin creado")
            
            # Verificar
            verificado = User.query.filter_by(username="admin").first()
            if verificado and verificado.check_password("1234"):
                print("✓ Contraseña verificada correctamente")
        else:
            print("✓ Usuario admin ya existe")

if __name__ == "__main__":
    print("=== INICIANDO APLICACIÓN ===")
    crear_admin()
    print("\n=== SERVIDOR INICIADO ===")
    print("🌐 http://localhost:5000")
    print("👤 Usuario: admin")
    print("🔑 Contraseña: 1234")
    app.run(debug=True)