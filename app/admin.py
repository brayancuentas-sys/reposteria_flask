from flask_login import current_user
from flask import redirect, url_for, abort
from flask_admin.contrib.sqla import ModelView
from .extensions import admin, db
from .models import User, Product, Category

class SecurityModelView(ModelView):
    column_exclude_list = ["password_hash"]
    column_searchable_list = ['username', 'role']
    column_filters = ['role', 'active']
    
    def is_accessible(self):
        return current_user.is_authenticated and current_user.role == "admin"

    def inaccessible_callback(self, name, **kwargs):
        if not current_user.is_authenticated:
            return redirect(url_for("auth.login"))
        return abort(403)

class ProductView(ModelView):
    column_list = ['name', 'price', 'stock', 'category', 'owner.username', 'created_at']
    column_searchable_list = ['name', 'description', 'category']
    column_filters = ['category', 'price', 'stock']
    column_editable_list = ['price', 'stock']
    form_columns = ['name', 'description', 'price', 'stock', 'category', 'image_url', 'user_id', 'category_id']
    
    def is_accessible(self):
        return current_user.is_authenticated and current_user.role == "admin"

class CategoryView(ModelView):
    column_list = ['name', 'description']
    form_columns = ['name', 'description']
    
    def is_accessible(self):
        return current_user.is_authenticated and current_user.role == "admin"

def configuracion_admin():
    admin.add_view(SecurityModelView(User, db.session))
    admin.add_view(CategoryView(Category, db.session))
    admin.add_view(ProductView(Product, db.session))