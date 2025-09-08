from flask import Blueprint, render_template,request, redirect, url_for, flash
from app import db, bcrypt, login_manager
from app.models import model
from flask_login import login_user, logout_user, login_required, current_user

auth_bp=Blueprint("auth", __name__)

@login_manager.user_loader
def load_user(id):
    return model.User.query.get(int(id))


@auth_bp.route("/register", methods=['GET','POST'])
def registation():
    
    if current_user.is_authenticated:
        return redirect(url_for("user.profile"))
    
    if request.method == 'POST':
        username=request.form.get('username')
        email=request.form.get('email')
        password=request.form.get('password')
        
        existing_user = model.User.query.filter(
            (model.User.username == username) | (model.User.email == email)
        ).first()
        if existing_user:
            return "Username or Email already exists. Please choose another."
            

        hashed_password=bcrypt.generate_password_hash(password).decode('UTF-8')
        
        add_user=model.User(
            username=username,
            email=email,
            password=hashed_password
        )
        db.session.add(add_user)
        db.session.commit()
        
        return redirect(url_for('auth.login'))
    return render_template("registeration.html")

@auth_bp.route("/login", methods=['GET','POST'])
def login():
    
    if current_user.is_authenticated:
        return redirect(url_for('user.profile'))
    
    if request.method == 'POST':
        email=request.form.get('email')
        password=request.form.get('password')
        
        user=model.User.query.filter_by(email=email).first();
        if user and bcrypt.check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('user.profile'))
        else:
            return "In-vaild user"
    return render_template("login.html")

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user();
    return redirect(url_for("auth.login"))