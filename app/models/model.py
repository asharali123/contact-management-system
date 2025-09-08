from app import db
from flask_login import UserMixin

#junction table
contact_group=db.Table(
    'contact_group',
    db.Column('contact_id', db.Integer, db.ForeignKey('contact.id'), primary_key=True),
    db.Column('group_id', db.Integer, db.ForeignKey('group.id'), primary_key=True)
)

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False, unique=True)
    email = db.Column(db.String(120), nullable=False, unique=True)
    password = db.Column(db.String(200), nullable=False)

    created_at = db.Column(db.DateTime(timezone=True), server_default=db.func.now())
    updated_at = db.Column(db.DateTime(timezone=True), onupdate=db.func.now())

    # Relationships
    contacts = db.relationship('Contact', back_populates='user', cascade='all, delete-orphan')
    groups = db.relationship('Group', back_populates='user', cascade='all, delete-orphan')
    
    def __repr__(self):
        return self.username


class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    name = db.Column(db.String(100), nullable=False)
    phone_number = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100))
    address = db.Column(db.String(200))
    notes = db.Column(db.Text)

    created_at = db.Column(db.DateTime(timezone=True), server_default=db.func.now())
    updated_at = db.Column(db.DateTime(timezone=True), onupdate=db.func.now())

    # Relationship back to User
    user = db.relationship('User', back_populates='contacts')
    
    
    #many-to-many relationship
    groups=db.relationship('Group', secondary=contact_group, back_populates='contacts')
    
    def __repr__(self):
        return self.name


class Group(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200))

    # Relationship back to User
    user = db.relationship('User', back_populates='groups')
    
    #many-to-many relationship
    contacts=db.relationship('Contact', secondary=contact_group, back_populates='groups')

