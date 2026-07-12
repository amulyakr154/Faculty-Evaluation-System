from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# DATABASE CONFIGURATION

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///feedback.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# DATABASE TABLE

class Feedback(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))
    usn = db.Column(db.String(50))
    year = db.Column(db.String(20))
    college = db.Column(db.String(50))
    department = db.Column(db.String(100))
    faculty = db.Column(db.String(100))
    subject = db.Column(db.String(100))

    # NEW FIELD
    subject_code = db.Column(db.String(20))

    rating = db.Column(db.String(10))
    feedback = db.Column(db.Text)

# HOME PAGE

@app.route('/')

def home():

    return render_template('index.html')

# EVALUATION PAGE

@app.route('/evaluation')

def evaluation():

    return render_template('evaluation.html')

# SUBMIT FEEDBACK

@app.route('/submit', methods=['POST'])

def submit():
    
    # Check if feedback already exists
    existing_feedback = Feedback.query.filter_by(
        usn=request.form['usn'],
        subject_code=request.form['subject_code']
    ).first()

    if existing_feedback:
        return '''

        <html>

        <head>

        <title>Already Submitted</title>

        <style>

        body{
            display:flex;
            justify-content:center;
            align-items:center;
            height:100vh;
            background:#eef2ff;
            font-family:Arial;
        }

        .box{
            background:white;
            padding:40px;
            border-radius:20px;
            text-align:center;
            box-shadow:0 6px 20px rgba(0,0,0,0.1);
        }

        h2{
            color:red;
            margin-bottom:20px;
        }

        a{
            text-decoration:none;
            background:#2563eb;
            color:white;
            padding:12px 25px;
            border-radius:10px;
        }

        </style>

        </head>

        <body>

            <div class="box">

                <h2>❌ You have already submitted feedback for this subject.</h2>

                <a href="/">Back To Home</a>

            </div>

        </body>

        </html>

        '''

    new_feedback = Feedback(

        name=request.form['name'],
        usn=request.form['usn'],
        year=request.form['year'],
        college=request.form['college'],
        department=request.form['department'],
        faculty=request.form['faculty'],
        subject=request.form['subject'],
        subject_code=request.form['subject_code'],
        rating=request.form['rating'],
        feedback=request.form['feedback']

    )

    db.session.add(new_feedback)
    db.session.commit()

    return '''

    <html>

    <head>

    <title>Success</title>

    <style>

    body{
        display:flex;
        justify-content:center;
        align-items:center;
        height:100vh;
        background:#eef2ff;
        font-family:Arial;
    }

    .success-box{
        background:white;
        padding:50px;
        border-radius:20px;
        text-align:center;
        box-shadow:0 6px 20px rgba(0,0,0,0.1);
    }

    h1{
        color:green;
        margin-bottom:20px;
    }

    a{
        text-decoration:none;
        background:#2563eb;
        color:white;
        padding:12px 25px;
        border-radius:10px;
    }

    </style>

    </head>

    <body>

        <div class="success-box">

            <h1>Feedback Submitted Successfully ✅</h1>

            <a href="/">Back To Home</a>

        </div>

    </body>

    </html>

    '''


# ADMIN LOGIN + DASHBOARD

@app.route('/admin', methods=['GET', 'POST'])
def admin():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']
        subject_code = request.form['subject_code']

        if username == 'admin' and password == 'GMIT@2026':

            feedbacks = Feedback.query.filter_by(subject_code=subject_code).all()

            return render_template(
                'admin.html',
                feedbacks=feedbacks
            )

        else:

            return render_template(
                'login.html',
                error='Invalid Username or Password'
            )

    return render_template('login.html')


# RUN APPLICATION

if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)