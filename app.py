from config import app, login_manager, db
from models import User, Item
from flask_login import current_user, login_required, login_user
from flask import render_template, redirect, url_for, flash
from forms import RegisterForm, LoginForm
from werkzeug.security import generate_password_hash, check_password_hash

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
@login_required
def home():
    # posts = Item.query.filter(Item.reporter != current_user.id).order_by(Item.reported_at.desc()).all()
    return render_template('home.html') #, posts=posts

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        if User.query.filter_by(email=form.email.data).first():
            flash("Bu email allaqachon ro'yxatdan o'tgan! Iltimos, tizimga kiring.", "warning")
            return redirect(url_for('login'))
        
        hashed_pw = generate_password_hash(form.password.data)
        new_user = User(
            full_name=form.full_name.data,
            email=form.email.data,
            password_hash=hashed_pw,
            contact=form.contact.data,
        )
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()

        if not user:
            return redirect(url_for('register'))

        if check_password_hash(user.password_hash, form.password.data):
            login_user(user)
            return redirect(url_for('home'))
        else:
            flash("Login yoki parol noto'g'ri!", "danger")
    
    return render_template('login.html', form=form)
