from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
import requests

app = Flask(__name__)
app.secret_key = "agriassist"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db = SQLAlchemy(app)

# Database Model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    password = db.Column(db.String(100))

class Crop(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    crop_name = db.Column(db.String(100))
    season = db.Column(db.String(100))
    area = db.Column(db.String(100))

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Register
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        user = User(name=name, email=email, password=password)
        db.session.add(user)
        db.session.commit()

        return redirect('/login')

    return render_template('register.html')

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        user = User.query.filter_by(email=email, password=password).first()

        if user:
            session['user'] = user.name
            return redirect('/dashboard')

    return render_template('login.html')

# Dashboard
@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        return render_template('dashboard.html', user=session['user'])

    return redirect('/login')

# Crop Management Page
@app.route('/crops', methods=['GET', 'POST'])
def crops():

    if request.method == 'POST':

        crop_name = request.form['crop_name']
        season = request.form['season']
        area = request.form['area']

        crop = Crop(
            crop_name=crop_name,
            season=season,
            area=area
        )

        db.session.add(crop)
        db.session.commit()

    all_crops = Crop.query.all()

    return render_template(
        'crops.html',
        crops=all_crops
    )

# Fertilizer Guide Page
@app.route('/fertilizer')
def fertilizer():

    fertilizers = [
        {
            "crop": "Rice",
            "fertilizer": "Urea, DAP",
            "purpose": "Improves growth and yield"
        },
        {
            "crop": "Wheat",
            "fertilizer": "NPK 20:20:20",
            "purpose": "Enhances grain production"
        },
        {
            "crop": "Maize",
            "fertilizer": "Urea, Potash",
            "purpose": "Supports healthy plant development"
        },
        {
            "crop": "Tomato",
            "fertilizer": "Compost, NPK",
            "purpose": "Improves fruit quality"
        },
        {
            "crop": "Potato",
            "fertilizer": "Potassium Sulphate",
            "purpose": "Increases tuber growth"
        }
    ]

    return render_template(
        'fertilizer.html',
        fertilizers=fertilizers
    )

# Market Prices Page
@app.route('/market')
def market():
    crops = [
        {"name": "Rice", "price": "₹3200 / Quintal"},
        {"name": "Wheat", "price": "₹2800 / Quintal"},
        {"name": "Maize", "price": "₹2400 / Quintal"},
        {"name": "Tomato", "price": "₹1800 / Quintal"},
        {"name": "Onion", "price": "₹2200 / Quintal"},
        {"name": "Potato", "price": "₹2000 / Quintal"}
    ]

    return render_template("market.html", crops=crops)

# Weather API
@app.route('/weather', methods=['GET', 'POST'])
def weather():

    city = "Bangalore"

    if request.method == 'POST':
        city = request.form['city']

    api_key = "263cee430c9ebf68efc638d9cfcba18e"

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    weather_data = {
        "city": city,
        "temperature": data['main']['temp'],
        "humidity": data['main']['humidity'],
        "condition": data['weather'][0]['main'],
        "wind": data['wind']['speed']
    }

    return render_template(
        'weather.html',
        weather=weather_data
    )
    
# Logout
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)

