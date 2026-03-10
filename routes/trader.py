from flask import Blueprint, render_template, request, session, redirect, url_for
from models import db, Transaction

trader_bp = Blueprint('trader', __name__)

@trader_bp.route('/dashboard')
def dashboard():
    if 'user' not in session: return redirect(url_for('auth.login'))
    trades = Transaction.query.filter_by(username=session['user']).all()
    return render_template('dashboard.html', trades=trades)

@trader_bp.route('/buy', methods=['POST'])
def buy():
    new_trade = Transaction(
        username=session['user'],
        symbol=request.form['symbol'].upper(),
        quantity=request.form['qty'],
        type='BUY'
    )
    db.session.add(new_trade)
    db.session.commit()
    print(f"TRADE ALERT: {session['user']} bought {new_trade.quantity} of {new_trade.symbol}")
    return redirect(url_for('trader.dashboard'))