import os
from flask import Flask, redirect, url_for
from models import db, User
from werkzeug.security import generate_password_hash

# Import Blueprints from your routes folder
from routes.auth import auth_bp
from routes.trader import trader_bp
from routes.admin import admin_bp

app = Flask(__name__)

# --- Configuration ---
app.secret_key = 'local_trading_secret_key'

# Define the local SQLite database path
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the database with the app
db.init_app(app)

# --- Register Blueprints ---
# This links the separate route files to the main app
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(trader_bp, url_prefix='/trader')
app.register_blueprint(admin_bp, url_prefix='/admin')

# --- Default Route ---
@app.route('/')
def index():
    return redirect(url_for('auth.login'))

# --- Database Initialization & Local Setup ---
if __name__ == '__main__':
    with app.app_context():
        # 1. Create the database.db file and tables automatically
        db.create_all()
        
        # 2. Create a default Admin user if it doesn't exist
        # This allows you to log in and test the Admin Dashboard immediately
        if not User.query.filter_by(username='admin').first():
            hashed_pw = generate_password_hash('admin123')
            admin_user = User(
                username='admin', 
                password=hashed_pw, 
                role='admin'
            )
            db.session.add(admin_user)
            db.session.commit()
            print("------------------------------------------")
            print("LOCAL DB INITIALIZED: database.db created.")
            print("DEFAULT ADMIN CREATED -> User: admin | Pass: admin123")
            print("------------------------------------------")

    # Start the local development server
    app.run(host='127.0.0.1', port=5000, debug=True)