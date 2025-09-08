from flask import Flask,render_template, redirect,url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager, current_user
from flask_bcrypt import Bcrypt
from flask_wtf import CSRFProtect

db=SQLAlchemy()
migrate=Migrate()
csrf=CSRFProtect()
bcrypt=Bcrypt()
login_manager=LoginManager()
login_manager.login_view = "auth.login"

def create_app():
    app=Flask(__name__)
    
    app.config.from_object('config.Config')
    
    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    
       
    from app.routes.auth import auth_bp
    from app.routes.user import user_bp
    from app.routes.contact import contact_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(contact_bp)
    
    @app.route("/")
    def home():
        if current_user.is_authenticated:
            return redirect(url_for('user.profile'))
        return render_template("index.html")
    
    @app.errorhandler(404)
    def not_found(e):
        return render_template("404.html")

    
    return app