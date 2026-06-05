from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    address = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone_number = db.Column(db.String(20), nullable=False)
    dob = db.Column(db.String(20), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    state_of_origin = db.Column(db.String(100), nullable=False)
    lga = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    year_of_study = db.Column(db.Integer, nullable=False)
    student_number = db.Column(db.String(50), nullable=True) # Making it optional as it's not in the new form
    image_path = db.Column(db.String(255), nullable=False)
    admission_status = db.Column(db.String(20), default='Pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'full_name': f"{self.first_name} {self.last_name}",
            'address': self.address,
            'email': self.email,
            'phone_number': self.phone_number,
            'dob': self.dob,
            'gender': self.gender,
            'state_of_origin': self.state_of_origin,
            'lga': self.lga,
            'department': self.department,
            'year_of_study': self.year_of_study,
            'student_number': self.student_number,
            'image_path': self.image_path,
            'admission_status': self.admission_status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }
