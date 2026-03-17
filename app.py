import os
import csv
import io
from datetime import datetime
from flask import (Flask, render_template, request, redirect, url_for,
                   session, flash, jsonify, make_response)
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'hpt-ryk-nashik-college-2026-secret')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///college.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ─────────────────────────────────────────────
# DATABASE MODELS
# ─────────────────────────────────────────────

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
    name         = db.Column(db.String(200))
    phone        = db.Column(db.String(15))
    email        = db.Column(db.String(200))
    enquiry_type = db.Column(db.String(100))
    subject      = db.Column(db.String(300))
    message      = db.Column(db.Text)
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


# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

ADMIN_USER = 'admin'
ADMIN_PASS = 'admin123'

def admin_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('admin_logged_in'):
            flash('Please log in as admin first.', 'error')
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated

def student_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('student_id'):
            flash('Please log in first.', 'error')
            return redirect(url_for('student_login'))
        return f(*args, **kwargs)
    return decorated

def make_student_id():
    import time
    return 'STU' + str(int(time.time() * 1000))


# ─────────────────────────────────────────────
# PUBLIC PAGES
# ─────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/admissions')
def admissions():
    return render_template('admissions.html')

@app.route('/departments')
def departments():
    return render_template('departments.html')

@app.route('/research')
def research():
    return render_template('research.html')


# ─────────────────────────────────────────────
# CONTACT
# ─────────────────────────────────────────────

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        errors = []
        name    = request.form.get('name', '').strip()
        phone   = request.form.get('phone', '').strip()
        email   = request.form.get('email', '').strip()
        subject = request.form.get('subject', '').strip()
        message = request.form.get('message', '').strip()

        if not name:    errors.append('Name is required.')
        if not email:   errors.append('Email is required.')
        if not subject: errors.append('Subject is required.')
        if not message: errors.append('Message is required.')

        if errors:
            return jsonify({'success': False, 'errors': errors}), 400

        msg = ContactMessage(
            name         = name,
            phone        = phone,
            email        = email,
            enquiry_type = request.form.get('enquiryType', ''),
            subject      = subject,
            message      = message,
        )
        db.session.add(msg)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Message sent successfully!'})

    return render_template('contact.html')


# ─────────────────────────────────────────────
# ADMISSION FORM
# ─────────────────────────────────────────────

@app.route('/admission', methods=['GET', 'POST'])
def admission():
    if request.method == 'POST':
        errors = []
        required = ['name', 'dob', 'fatherName', 'motherName', 'gender',
                    'phone', 'email', 'address', 'city', 'state',
                    'course', 'category', 'percentage10', 'year10',
                    'percentage12', 'year12']
        data = {k: request.form.get(k, '').strip() for k in request.form}

        for field in required:
            if not request.form.get(field, '').strip():
                errors.append(f'{field} is required.')

        if errors:
            return jsonify({'success': False, 'errors': errors}), 400

        sid = make_student_id()
        course = request.form.get('course', '')
        stream = 'Arts' if course.startswith('B.A.') else ('Science' if course.startswith('B.Sc.') else '')

        app_obj = AdmissionApplication(
            student_id    = sid,
            name          = request.form.get('name', ''),
            dob           = request.form.get('dob', ''),
            father_name   = request.form.get('fatherName', ''),
            mother_name   = request.form.get('motherName', ''),
            gender        = request.form.get('gender', ''),
            nationality   = request.form.get('nationality', ''),
            phone         = request.form.get('phone', ''),
            email         = request.form.get('email', ''),
            religion      = request.form.get('religion', ''),
            address       = request.form.get('address', ''),
            city          = request.form.get('city', ''),
            district      = request.form.get('district', ''),
            state         = request.form.get('state', ''),
            pincode       = request.form.get('pincode', ''),
            stream        = stream,
            course        = course,
            academic_year = request.form.get('academicYear', ''),
            category      = request.form.get('category', ''),
            board10       = request.form.get('board10', ''),
            percentage10  = float(request.form.get('percentage10', 0) or 0),
            year10        = int(request.form.get('year10', 0) or 0),
            board12       = request.form.get('board12', ''),
            percentage12  = float(request.form.get('percentage12', 0) or 0),
            year12        = int(request.form.get('year12', 0) or 0),
            scholarship   = request.form.get('scholarshipApply', ''),
            sports        = request.form.get('sports', ''),
            guardian      = request.form.get('guardian', ''),
            guardian_phone= request.form.get('guardianPhone', ''),
            notes         = request.form.get('notes', ''),
            status        = 'Pending',
        )
        db.session.add(app_obj)
        db.session.commit()
        return jsonify({'success': True, 'studentId': sid})

    return render_template('admission.html')


# ─────────────────────────────────────────────
# STUDENT AUTH
# ─────────────────────────────────────────────

@app.route('/student-login')
def student_login():
    if session.get('student_id'):
        return redirect(url_for('student_portal'))
    return render_template('student_login.html')

@app.route('/student/register', methods=['POST'])
def student_register():
    name       = request.form.get('name', '').strip()
    email      = request.form.get('email', '').strip().lower()
    student_id = request.form.get('studentId', '').strip().upper()
    dob        = request.form.get('dob', '').strip()
    password   = request.form.get('password', '').strip()

    if not all([name, email, dob, password]):
        return jsonify({'success': False, 'error': 'All required fields must be filled.'}), 400

    if StudentAccount.query.filter_by(email=email).first():
        return jsonify({'success': False, 'error': 'An account with this email already exists.'}), 400

    acc = StudentAccount(name=name, email=email, student_id=student_id, dob=dob, password=password)
    db.session.add(acc)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Account created! You can now sign in.'})

@app.route('/student/login', methods=['POST'])
def student_login_post():
    email    = request.form.get('email', '').strip().lower()
    password = request.form.get('password', '').strip()

    acc = StudentAccount.query.filter_by(email=email).first()
    if not acc:
        return jsonify({'success': False, 'error': 'No account found with this email.'}), 401
    if acc.password != password:
        return jsonify({'success': False, 'error': 'Incorrect password.'}), 401

    session['student_id']    = acc.id
    session['student_name']  = acc.name
    session['student_email'] = acc.email

    # Try to find linked application
    app_data = None
    if acc.student_id:
        app_obj = AdmissionApplication.query.filter_by(student_id=acc.student_id).first()
        if app_obj:
            app_data = app_obj.to_dict()

    return jsonify({'success': True, 'name': acc.name, 'studentId': acc.student_id, 'appData': app_data})

@app.route('/student/portal')
@student_required
def student_portal():
    acc = StudentAccount.query.get(session['student_id'])
    app_obj = None
    if acc and acc.student_id:
        app_obj = AdmissionApplication.query.filter_by(student_id=acc.student_id).first()
    return render_template('student_portal.html', account=acc, application=app_obj)

@app.route('/student/logout')
def student_logout():
    session.pop('student_id', None)
    session.pop('student_name', None)
    session.pop('student_email', None)
    return redirect(url_for('student_login'))


# ─────────────────────────────────────────────
# ADMIN AUTH
# ─────────────────────────────────────────────

@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    if session.get('admin_logged_in'):
        return redirect(url_for('admin_dashboard'))
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        if username == ADMIN_USER and password == ADMIN_PASS:
            session['admin_logged_in'] = True
            return redirect(url_for('admin_dashboard'))
        flash('Invalid username or password.', 'error')
    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('admin_login'))

@app.route('/admin-dashboard')
@admin_required
def admin_dashboard():
    return render_template('admin_dashboard.html')


# ─────────────────────────────────────────────
# ADMIN API
# ─────────────────────────────────────────────

@app.route('/api/students')
@admin_required
def api_students():
    apps = AdmissionApplication.query.order_by(AdmissionApplication.submitted_at.desc()).all()
    return jsonify([a.to_dict() for a in apps])

@app.route('/api/students/<int:app_id>/status', methods=['POST'])
@admin_required
def api_update_status(app_id):
    app_obj = AdmissionApplication.query.get_or_404(app_id)
    status = request.json.get('status')
    if status not in ('Pending', 'Approved', 'Rejected'):
        return jsonify({'error': 'Invalid status'}), 400
    app_obj.status = status
    db.session.commit()
    return jsonify({'success': True, 'status': status})

@app.route('/api/students/<int:app_id>', methods=['DELETE'])
@admin_required
def api_delete_student(app_id):
    app_obj = AdmissionApplication.query.get_or_404(app_id)
    db.session.delete(app_obj)
    db.session.commit()
    return jsonify({'success': True})

@app.route('/api/stats')
@admin_required
def api_stats():
    total    = AdmissionApplication.query.count()
    pending  = AdmissionApplication.query.filter_by(status='Pending').count()
    approved = AdmissionApplication.query.filter_by(status='Approved').count()
    arts     = AdmissionApplication.query.filter_by(stream='Arts').count()
    science  = AdmissionApplication.query.filter_by(stream='Science').count()
    return jsonify({'total': total, 'pending': pending, 'approved': approved,
                    'arts': arts, 'science': science})

@app.route('/api/export/csv')
@admin_required
def api_export_csv():
    apps = AdmissionApplication.query.order_by(AdmissionApplication.submitted_at.desc()).all()
    si = io.StringIO()
    writer = csv.writer(si)
    writer.writerow(['StudentID','Name','DOB','Father','Mother','Gender','Phone','Email',
                     'City','State','Stream','Course','Category','Board10','Pct10','Year10',
                     'Board12','Pct12','Year12','Scholarship','Status','SubmittedAt'])
    for a in apps:
        writer.writerow([a.student_id, a.name, a.dob, a.father_name, a.mother_name,
                         a.gender, a.phone, a.email, a.city, a.state, a.stream, a.course,
                         a.category, a.board10, a.percentage10, a.year10,
                         a.board12, a.percentage12, a.year12, a.scholarship,
                         a.status, a.submitted_at])
    output = make_response(si.getvalue())
    output.headers['Content-Disposition'] = 'attachment; filename=students.csv'
    output.headers['Content-Type'] = 'text/csv'
    return output

@app.route('/api/messages')
@admin_required
def api_messages():
    msgs = ContactMessage.query.order_by(ContactMessage.submitted_at.desc()).all()
    return jsonify([{
        'id': m.id, 'name': m.name, 'email': m.email,
        'subject': m.subject, 'message': m.message,
        'enquiryType': m.enquiry_type,
        'submittedAt': m.submitted_at.isoformat() if m.submitted_at else None
    } for m in msgs])


# ─────────────────────────────────────────────
# ERROR HANDLERS
# ─────────────────────────────────────────────

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(e):
    return render_template('500.html'), 500


# ─────────────────────────────────────────────
# INIT
# ─────────────────────────────────────────────

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
