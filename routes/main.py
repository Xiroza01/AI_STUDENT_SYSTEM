from flask import Blueprint, redirect, url_for, g

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    if g.user:
        if g.user['role'] == 'admin':
            return redirect(url_for('admin.dashboard'))
        else:
            return redirect(url_for('student.dashboard'))
    return redirect(url_for('auth.login'))
