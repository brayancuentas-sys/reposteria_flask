from app import create_app
from app.extensions import db
from app.models import User, Product, Category

app = create_app()

def seed_data():
    with app.app_context():
        print("=== SEMBRANDO DATOS DE PRUEBA ===")
        
        # Obtener admin
        admin = User.query.filter_by(username="admin").first()
        if not admin:
            admin = User(username="admin", role="admin")
            admin.set_password("1234")
            db.session.add(admin)
            db.session.commit()
        
        # Crear categorías
        categorias = [
            Category(name="Tortas", description="Tortas artesanales"),
            Category(name="Galletas", description="Galletas de todo tipo"),
            Category(name="Postres", description="Postres variados"),
        ]
        
        for cat in categorias:
            if not Category.query.filter_by(name=cat.name).first():
                db.session.add(cat)
        db.session.commit()
        
        # Crear productos
        productos = [
            Product(name="Torta de Chocolate", price=25.99, stock=10, 
                   category="Tortas", user_id=admin.id,
                   description="Deliciosa torta de chocolate"),
            Product(name="Galletas de Mantequilla", price=8.50, stock=50,
                   category="Galletas", user_id=admin.id,
                   description="Galletas crujientes"),
        ]
        
        for prod in productos:
            if not Product.query.filter_by(name=prod.name).first():
                db.session.add(prod)
        db.session.commit()
        
        print("✓ Datos de prueba creados")

if __name__ == "__main__":
    seed_data()