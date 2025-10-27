from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///contingency.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class ContingencyForm(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    state = db.Column(db.String(100))
    date = db.Column(db.String(50))
    year = db.Column(db.String(10))
    law_firm = db.Column(db.String(200))
    law_city = db.Column(db.String(200))
    law_state = db.Column(db.String(200))
    client_name = db.Column(db.String(200))
    client_city = db.Column(db.String(200))
    client_state = db.Column(db.String(200))
    legal_subject = db.Column(db.String(300))
    legal_description = db.Column(db.String(300))
    legal_date = db.Column(db.String(100))
    option_a = db.Column(db.Boolean)
    option_b = db.Column(db.Boolean)
    option_c = db.Column(db.Boolean)
    option_d = db.Column(db.Boolean)
    for_all_settlements = db.Column(db.Boolean)

@app.route('/')
def index():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    form = ContingencyForm(
        state=request.form.get('state'),
        date=request.form.get('date'),
        year=request.form.get('year'),
        law_firm=request.form.get('law_firm'),
        law_city=request.form.get('law_city'),
        law_state=request.form.get('law_state'),
        client_name=request.form.get('client_name'),
        client_city=request.form.get('client_city'),
        client_state=request.form.get('client_state'),
        legal_subject=request.form.get('legal_subject'),
        legal_description=request.form.get('legal_description'),
        legal_date=request.form.get('legal_date'),
        for_all_settlements=('for_all_settlements' in request.form),
        option_a=('option_a' in request.form),
        option_b=('option_b' in request.form),
        option_c=('option_c' in request.form),
        option_d=('option_d' in request.form)
    )
    db.session.add(form)
    db.session.commit()
    return render_template('success.html')


@app.route('/admin')
def admin():
    entries = ContingencyForm.query.all()
    return render_template('admin.html', entries=entries)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
