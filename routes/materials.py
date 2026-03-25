import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, send_from_directory, g
from werkzeug.utils import secure_filename
from routes.auth import login_required, admin_required
from database import get_db

bp = Blueprint('materials', __name__, url_prefix='/materials')

ALLOWED_EXTENSIONS = {'pdf', 'txt', 'doc', 'docx', 'ppt', 'pptx', 'png', 'jpg', 'jpeg', 'mp4', 'mkv'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp.route('/', methods=('GET',))
@login_required
def list_materials():
    db = get_db()
    materials = db.execute('SELECT * FROM materials ORDER BY upload_date DESC').fetchall()
    
    if g.user['role'] == 'admin':
        return render_template('admin/materials.html', materials=materials)
    else:
        return render_template('student/materials.html', materials=materials)

@bp.route('/upload', methods=('POST',))
@login_required
@admin_required
def upload_material():
    if 'file' not in request.files:
        flash('No file part')
        return redirect(url_for('materials.list_materials'))
        
    file = request.files['file']
    title = request.form['title']
    subject = request.form['subject']
    
    if file.filename == '':
        flash('No selected file')
        return redirect(url_for('materials.list_materials'))
        
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        db = get_db()
        db.execute(
            'INSERT INTO materials (title, filename, subject) VALUES (?, ?, ?)',
            (title, filename, subject)
        )
        db.commit()
        flash('Material uploaded successfully!')
    else:
        flash('File type not allowed.')
        
    return redirect(url_for('materials.list_materials'))

@bp.route('/download/<filename>')
@login_required
def download_material(filename):
    return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename, as_attachment=True)

@bp.route('/delete/<int:id>', methods=('POST',))
@login_required
@admin_required
def delete_material(id):
    db = get_db()
    material = db.execute('SELECT * FROM materials WHERE id = ?', (id,)).fetchone()
    if material:
        try:
            os.remove(os.path.join(current_app.config['UPLOAD_FOLDER'], material['filename']))
        except OSError:
            pass # File might not exist
        db.execute('DELETE FROM materials WHERE id = ?', (id,))
        db.commit()
        flash('Material deleted successfully!')
        
    return redirect(url_for('materials.list_materials'))
