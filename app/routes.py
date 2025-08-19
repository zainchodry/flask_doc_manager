from flask import request, render_template, redirect, url_for,flash,Blueprint, current_app, send_from_directory
from app.extenshions import *
from flask_login import login_user, logout_user, login_required, current_user
from . forms import *
from werkzeug.security import generate_password_hash, check_password_hash
from . models import *
import os, uuid
from werkzeug.utils import secure_filename



main = Blueprint("main", __name__)


@main.route("/register", methods = ["GET", "POST"])
def register():
    form = RegisterForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            if User.query.filter_by(email = form.email.data).first():
                flash("Email ALready Exists", "danger")
                return redirect(url_for("main.register"))
            
            if form.password.data != form.confirm_password.data:
                flash("Your Password and Confirm-Password Will Not Same","danger")
                return redirect(url_for("main.register"))
            
            if len(form.password.data) < 8:
                flash("Password Must Be Greater Then 8 Digits","danger")
                return redirect(url_for("main.register"))
            
            if not form.email.data.endswith("@gmail.com"):
                flash("Email Must Be Ends With @gmail.com")
                return redirect(url_for("main.register"))
            
            hash_password = generate_password_hash(form.password.data)

            user = User(
                username = form.username.data,
                email = form.email.data,
                password = hash_password
            )
            db.session.add(user)
            db.session.commit()
            flash("Account Were Created Successfully","info")
            return redirect(url_for("main.login"))
    else:
        form = RegisterForm()
    return render_template("register.html", form = form)



@main.route("/login", methods = ["GET", "POST"])
def login():
    form = LoginForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            user = User.query.filter_by(email = form.email.data).first()
            if user and check_password_hash(user.password, form.password.data):
                login_user(user)
                flash("You Logged In Successfully", "info")
                return redirect(url_for("main.index"))
            else:
                flash("Invalid Email Or Password", "danger")
    return render_template("login.html", form = form)




@main.route("/logout")
def logout():
    logout_user()
    flash("You Logout Successfully", "info")
    return redirect(url_for("main.login"))





def allowed_file(filename):
    return "." in filename and filename.rsplit(".",1)[1].lower() in current_app.config["ALLOWED_EXTENSIONS"]



@main.route("/")
@login_required
def index():
    docs = Document.query.filter_by(user_id = current_user.id).all()
    return render_template("index.html", docs = docs)




@main.route("/upload", methods = ["GET", "POST"])
@login_required
def upload():
    form = UploadForm()
    if form.validate_on_submit():
        file = form.file.data
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            unique_name = f"{uuid.uuid4().hex}_{filename}"
            path = os.path.join(current_app.config["UPLOAD_FOLDER"], unique_name)
            os.makedirs(current_app.config["UPLOAD_FOLDER"], exist_ok=True)
            file.save(path)

            doc = Document(filename=unique_name, original_filename=filename, user_id=current_user.id)
            db.session.add(doc)
            db.session.commit()
            flash("File uploaded successfully")
            return redirect(url_for("main.index"))
        else:
            flash("Invalid file type")
    return render_template("upload.html", form=form)




@main.route("/download/<int:doc_id>")
def download(doc_id):
    doc = Document.query.get_or_404(doc_id)
    if doc.user_id != current_user.id:
        flash("You Donot Have Permissions To Download This File", "danger")
        return redirect(url_for("main.index"))
    return send_from_directory(current_app.config["UPLOAD_FOLDER"], doc.filename, as_attachment=True)
