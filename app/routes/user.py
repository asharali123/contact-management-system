from flask import Blueprint, render_template, session, request, redirect, url_for, flash
from app import db
from app.models import model
from flask_login import current_user, login_required

user_bp=Blueprint("user", __name__)

@user_bp.route("/user/profile")
@login_required
def profile():
    result=model.User.query.filter_by(id=current_user.id).first_or_404()
    return render_template("user_profile.html", user=result)


@user_bp.route("/user/profile_update", methods=['GET','POST'])
@login_required
def update_profile():
    user=model.User.query.filter_by(id=current_user.id).first_or_404() 
    return render_template("profile_update.html", user=user)


@user_bp.route("/user/update_done", methods=['POST','GET'])
@login_required
def update_done():
    if request.method == "POST":
        user_id=request.form.get("user_id")
        user=model.User.query.filter_by(id=user_id).first_or_404()
            
        name=request.form.get('name')
        email=request.form.get('email')
             
        user.username=name
        user.email=email
        
        db.session.commit()
        return redirect(url_for('user.profile'))
    return render_template("profile_update.html", user=user)

@user_bp.route('/user/delete', methods=['POST','GET'])
@login_required
def delete_profile():
    db.session.delete(current_user)
    db.session.commit()
    return redirect(url_for('auth.logout'))

@user_bp.route('/user/group', methods=['POST','GET'])
@login_required
def group():
    if request.method == 'POST':
        group_name=request.form.get('group_name')
        desp=request.form.get('desp')
        
        group=model.Group(
            name=group_name,
            description=desp,
            user=current_user
        )
        db.session.add(group)
        db.session.commit()
        return redirect(url_for('user.profile'))
    return render_template("make_group.html")

@user_bp.route('/user/group/all')
@login_required
def all_group():
    all_group=model.Group.query.filter_by(user_id=current_user.id).all()
    return render_template("all_group.html", all_group=all_group)

@user_bp.route('/user/group/add',methods=['POST','GET'])
@login_required
def add_contact_group():
    contact_id = request.form.get("contact_id")
    group_id = request.form.get("group_id")

    contact=model.Contact.query.filter_by(id=contact_id).first()
    group=model.Group.query.filter_by(id=group_id).first()
    
    if not contact or not group:
        return "Invalid contact or group!", "danger"
        
    
    group.contacts.append(contact)
    db.session.commit()
    print(contact.name)
    print(group.name)
    return redirect(url_for("contact.all_contact"))
