from flask import Blueprint, render_template, session, request, redirect, url_for, flash
from app import db, bcrypt, login_manager
from app.models import model
from flask_login import current_user, login_required

contact_bp=Blueprint("contact", __name__)

@contact_bp.route("/contact/add_contact", methods=['GET','POST'])
@login_required
def add_contact():
    if request.method == 'POST':
        name=request.form.get('name')
        phone_number=request.form.get('phone_number')
        email=request.form.get('email')
        address=request.form.get('address')
        notes=request.form.get("notes")
        
        if not name or not phone_number:
            flash("Name and phone number are required.", "danger")
            return redirect(url_for("contact.add_contact"))

        
               
        new_contact=model.Contact(
            name=name,
            phone_number=phone_number,
            email=email,
            address=address,
            notes=notes,
            user=current_user
        )
        db.session.add(new_contact)
        db.session.commit()
        return redirect(url_for('contact.all_contact'))
    return render_template("add_contact.html")

@contact_bp.route("/contact/search", methods=['GET','POST'])
@login_required
def search_contact():
    results=[]
    if request.method == 'POST':
        search = request.form.get('search')
        results=model.Contact.query.filter_by(name=search).all()
    return render_template("search_contact.html", contact=results)

@contact_bp.route("/contact/all", methods=['GET','POST'])
@login_required
def all_contact():
    all_contact=model.Contact.query.filter_by(user_id=current_user.id).all()
    all_groups=model.Group.query.filter_by(user_id=current_user.id).all()
    return render_template("all_contact.html", all_contact=all_contact, all_groups=all_groups)


@contact_bp.route("/contact/update", methods=['GET','POST'])
@login_required
def update_data():
    contact_id=request.args.get('contact_id', type=int)
    contact=model.Contact.query.filter_by(id=contact_id, user_id=current_user.id ).first_or_404()
    return render_template("update_contact.html", contact=contact)


@contact_bp.route("/contact/update_done", methods=['GET','POST'])
@login_required
def update_done():
    if request.method == 'POST':    
        contact_id=request.form.get('contact_id', type=int)
        contact=model.Contact.query.filter_by(id=contact_id, user_id=current_user.id ).first()
        if contact:
            contact.name=request.form.get('name')
            contact.phone_number=request.form.get('phone_number')
            contact.email=request.form.get('email')
            contact.address=request.form.get('address')
            contact.notes=request.form.get('notes')
            
            db.session.commit()
            return redirect(url_for('contact.all_contact'))
                    
    return render_template("update_contact.html", contact=contact)


@contact_bp.route("/contact/delete", methods=['GET','POST'])
@login_required
def delete_data():
    contact_id=request.args.get('contact_id', type=int)
    contact=model.Contact.query.filter_by(id=contact_id, user_id=current_user.id ).first_or_404()
    
    db.session.delete(contact)
    db.session.commit()
    return redirect(url_for("contact.all_contact"))

