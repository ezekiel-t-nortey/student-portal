import os
from flask import Flask, render_template, request, redirect, url_for, jsonify, flash
from werkzeug.utils import secure_filename
from models import db, Student

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///portal.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')
app.config['SECRET_KEY'] = 'secret_student_portal_key'

# Ensure upload directory exists
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

db.init_app(app)

with app.app_context():
    db.create_all()

# --- Routes ---

@app.route('/')
def landing_page():
    return render_template('index.html')

@app.route('/form')
def portal_form():
    return render_template('form.html')

@app.route('/api/departments')
def get_departments():
    # Asynchronous fetch for departments
    departments = ["Computer Science", "Engineering", "Mathematics", "Physics", "Arts", "Business", "Medicine"]
    return jsonify(departments)

# Sample mapping of States to LGAs (Nigeria context)
STATE_LGAS = {
    "Lagos": ["Ikeja", "Lagos Island", "Alimosho", "Epe", "Surulere", "Badagry"],
    "Kano": ["Tarauni", "Kumbotso", "Gwale", "Nassarawa", "Fagge", "Dala", "Kano Municipal"],
    "Rivers": ["Port Harcourt", "Obio-Akpor", "Okrika", "Eleme", "Bonny", "Degema"],
    "Oyo": ["Ibadan North", "Ibadan South West", "Ogbomosho North", "Oyo East", "Iseyin"],
    "Abia": ["Aba South", "Umuahia North", "Ohafia", "Bende"],
    "FCT Abuja": ["Garki", "Wuse", "Maitama", "Asokoro", "Gwarinpa", "Bwari", "Kuje"],
    "Enugu": ["Enugu North", "Enugu South", "Nsukka", "Udi"],
    "Kaduna": ["Kaduna North", "Kaduna South", "Zaria", "Sabon Gari"],
    "Delta": ["Warri South", "Asaba", "Ughelli North", "Sapele"],
    "Edo": ["Oredo", "Ikpoba-Okha", "Egor", "Etsako West"]
}

@app.route('/api/states')
def get_states():
    # Asynchronous fetch for states
    return jsonify(list(STATE_LGAS.keys()))

@app.route('/api/lgas')
def get_lgas():
    state = request.args.get('state')
    lgas = STATE_LGAS.get(state, [])
    return jsonify(lgas)

@app.route('/submit_form', methods=['POST'])
def submit_form():
    try:
        first_name = request.form.get('first_name')
        last_name = request.form.get('last_name')
        address = request.form.get('address')
        email = request.form.get('email')
        phone_number = request.form.get('phone_number')
        dob = request.form.get('dob')
        gender = request.form.get('gender')
        state_of_origin = request.form.get('state_of_origin')
        lga = request.form.get('lga')
        department = request.form.get('department')
        year_of_study = request.form.get('year_of_study')
        image = request.files.get('image')

        # Validation
        if not all([first_name, last_name, address, email, phone_number, dob, gender, state_of_origin, lga, department, year_of_study, image]):
            flash("All fields marked with * are required!")
            return redirect(url_for('portal_form'))

        # Save Image
        filename = secure_filename(image.filename)
        # Use email or timestamp to keep it unique
        import time
        filename = f"{int(time.time())}_{filename}"
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image.save(image_path)

        # Save to DB
        new_student = Student(
            first_name=first_name,
            last_name=last_name,
            address=address,
            email=email,
            phone_number=phone_number,
            dob=dob,
            gender=gender,
            state_of_origin=state_of_origin,
            lga=lga,
            department=department,
            year_of_study=year_of_study,
            image_path=filename
        )
        db.session.add(new_student)
        db.session.commit()

        return redirect(url_for('index_page'))
    except Exception as e:
        print(f"Error: {e}")
        db.session.rollback()
        flash("Failed to save details. Please try again.")
        return redirect(url_for('portal_form'))

@app.route('/students')
def index_page():
    students = Student.query.order_by(Student.created_at.desc()).all()
    return render_template('students.html', students=students)

@app.route('/student/<int:student_id>')
def student_details(student_id):
    student = Student.query.get_or_404(student_id)
    return render_template('details.html', student=student)

@app.route('/api/update_status/<int:student_id>', methods=['POST'])
def update_status(student_id):
    student = Student.query.get_or_404(student_id)
    data = request.get_json()
    new_status = data.get('status')
    if new_status:
        student.admission_status = new_status
        db.session.commit()
        return jsonify({"success": True, "new_status": new_status})
    return jsonify({"success": False}), 400

if __name__ == '__main__':
    app.run(debug=True)
