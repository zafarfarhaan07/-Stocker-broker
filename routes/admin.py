from flask import Blueprint, render_template, session, redirect, url_for
from models import db, User

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/dashboard')
def admin_dashboard():
    if session.get('role') != 'admin':
        return "Unauthorized", 403
    users = User.query.all()
    return render_template('admin.html', users=users)

@admin_bp.route('/delete/<int:user_id>')
def delete_trader(user_id):
    user = User.query.get(user_id)
    if user:
        db.session.delete(user)
        db.session.commit()
    return redirect(url_for('admin.admin_dashboard'))