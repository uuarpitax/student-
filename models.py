from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class AdmissionApplication(db.Model):
    __tablename__ = 'admission_applications'

    id            = db.Column(db.Integer, primary_key=True)
    student_id    = db.Column(db.String(50), unique=True, nullable=False)
    name          = db.Column(db.String(200), nullable=False)
    dob           = db.Column(db.String(20))
    father_name   = db.Column(db.String(200))
    mother_name   = db.Column(db.String(200))
    gender        = db.Column(db.String(20))
    nationality   = db.Column(db.String(50))
    phone         = db.Column(db.String(15))
    email         = db.Column(db.String(200))
    religion      = db.Column(db.String(50))
    address       = db.Column(db.Text)
    city          = db.Column(db.String(100))
    district      = db.Column(db.String(100))
    state         = db.Column(db.String(100))
    pincode       = db.Column(db.String(10))
    stream        = db.Column(db.String(50))
    course        = db.Column(db.String(200))
    academic_year = db.Column(db.String(20))
    category      = db.Column(db.String(50))
    board10       = db.Column(db.String(100))
    percentage10  = db.Column(db.Float)
    year10        = db.Column(db.Integer)
    board12       = db.Column(db.String(100))
    percentage12  = db.Column(db.Float)
    year12        = db.Column(db.Integer)
    scholarship   = db.Column(db.String(100))
    sports        = db.Column(db.String(200))
    guardian      = db.Column(db.String(200))
    guardian_phone= db.Column(db.String(15))
    notes         = db.Column(db.Text)
    status        = db.Column(db.String(20), default='Pending')
    submitted_at  = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id':           self.id,
            'studentId':    self.student_id,
            'name':         self.name,
            'dob':          self.dob,
            'fatherName':   self.father_name,
            'motherName':   self.mother_name,
            'gender':       self.gender,
            'phone':        self.phone,
            'email':        self.email,
            'city':         self.city,
            'state':        self.state,
            'stream':       self.stream,
            'course':       self.course,
            'category':     self.category,
            'board10':      self.board10,
            'percentage10': self.percentage10,
            'year10':       self.year10,
            'board12':      self.board12,
            'percentage12': self.percentage12,
            'year12':       self.year12,
            'status':       self.status,
            'submittedAt':  self.submitted_at.isoformat() if self.submitted_at else None,
        }


class ContactMessage(db.Model):
    __tablename__ = 'contact_messages'

    id           = db.Column(db.Integer, primary_key=True)
    name         = db.Column(db.String(200), nullable=False)
    phone        = db.Column(db.String(15))
    email        = db.Column(db.String(200), nullable=False)
    enquiry_type = db.Column(db.String(100))
    subject      = db.Column(db.String(300), nullable=False)
    message      = db.Column(db.Text, nullable=False)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)


class StudentAccount(db.Model):
    __tablename__ = 'student_accounts'

    id         = db.Column(db.Integer, primary_key=True)
    name       = db.Column(db.String(200), nullable=False)
    email      = db.Column(db.String(200), unique=True, nullable=False)
    student_id = db.Column(db.String(50))
    dob        = db.Column(db.String(20))
    password   = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
