from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from base.config.config_mysql import Config
from models import db, User, Trip, trip_participants
from datetime import datetime, date

app = Flask(__name__, template_folder='base/templates', static_folder='base/static')
app.config.from_object(Config)

# Configurar opciones del motor de base de datos para MySQL
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = Config.SQLALCHEMY_ENGINE_OPTIONS

db.init_app(app)

@app.route('/')
def home():
    if 'user_id' in session: 
        return redirect(url_for('dashboard'))
    return render_template('base.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        if not email or not password:
            flash('Por favor completa todos los campos.', 'error')
            return render_template('login.html')
        
        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            flash('¡Inicio de sesión exitoso!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('¡Correo o contraseña incorrectos!', 'error')
            return render_template('login.html')
    
    return render_template('login.html')

@app.route('/register', methods=['POST'])
def register():
    first_name = request.form['first_name']
    last_name = request.form['last_name']
    email = request.form['email']
    password = request.form['password']
    confirm_password = request.form['confirm_password']
    
    # Validaciones
    errors = []
    
    if not first_name or not last_name or not email or not password or not confirm_password:
        errors.append('Todos los campos son obligatorios.')
    
    if len(password) < 6:
        errors.append('La contraseña debe tener al menos 6 caracteres.')
    
    if password != confirm_password:
        errors.append('Las contraseñas no coinciden.')
    
    if User.query.filter_by(email=email).first():
        errors.append('Ya existe una cuenta con este correo electrónico.')
    
    username = f"{first_name} {last_name}"
    if User.query.filter_by(username=username).first():
        errors.append('Ya existe una cuenta con este nombre de usuario.')
    
    if errors:
        for error in errors:
            flash(error, 'error')
        return render_template('login.html')
    
    # Crear usuario
    user = User(
        username=username,
        email=email
    )
    user.set_password(password)
    
    db.session.add(user)
    db.session.commit()
    
    flash('¡Cuenta creada exitosamente! Ahora puedes iniciar sesión.', 'success')
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('Por favor inicia sesión para acceder al panel.', 'error')
        return redirect(url_for('login'))
    
    user = User.query.get(session['user_id'])
    
    user_trips = Trip.query.filter_by(creator_id=user.id).all()
    
    joined_trips = user.trips_joined
    
    favorite_trips = user.trips_favorited
    
    other_trips = Trip.query.filter(Trip.creator_id != user.id).all()
    
    return render_template('dashboard.html', 
        user=user, 
        user_trips=user_trips, 
        joined_trips=joined_trips,
        favorite_trips=favorite_trips,
        other_trips=other_trips)

@app.route('/add_trip', methods=['GET', 'POST'])
def add_trip():
    if 'user_id' not in session:
        flash('Por favor inicia sesión para agregar un viaje.', 'error')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        destination = request.form['destination']
        start_date_str = request.form['start_date']
        end_date_str = request.form['end_date']
        notes = request.form['notes']
        
        # Validations
        errors = []
        
        if not destination:
            errors.append('El destino es obligatorio.')
        
        if not start_date_str:
            errors.append('La fecha de inicio es obligatoria.')
        
        if not end_date_str:
            errors.append('La fecha de fin es obligatoria.')
        
        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('add_trip.html')
        
        try:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
            
            if start_date >= end_date:
                flash('La fecha de fin debe ser posterior a la fecha de inicio.', 'error')
                return render_template('add_trip.html')
            
            if start_date < date.today():
                flash('La fecha de inicio no puede ser en el pasado.', 'error')
                return render_template('add_trip.html')
                
        except ValueError:
            flash('Formato de fecha inválido. Use YYYY-MM-DD.', 'error')
            return render_template('add_trip.html')
        
        new_trip = Trip(destination=destination, 
            start_date=start_date, 
            end_date=end_date, 
            notes=notes, 
            creator_id=session['user_id'])
        db.session.add(new_trip)
        db.session.commit()
        
        flash('Viaje agregado exitosamente!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('add_trip.html')

@app.route('/trip/<int:trip_id>')
def trip_details(trip_id):
    if 'user_id' not in session:
        flash('Por favor inicia sesión para ver los detalles del viaje.', 'error')
        return redirect(url_for('login'))
    
    trip = Trip.query.get_or_404(trip_id)
    participants = trip.participants
    
    return render_template('trip_details.html', trip=trip, participants=participants)

@app.route('/join_trip/<int:trip_id>')
def join_trip(trip_id):
    if 'user_id' not in session:
        flash('Por favor inicia sesión para unirte a un viaje.', 'error')
        return redirect(url_for('login'))
    
    trip = Trip.query.get_or_404(trip_id)
    user = User.query.get(session['user_id'])
    
    if trip.creator_id == user.id:
        flash('No puedes unirte a tu propio viaje.', 'error')
        return redirect(url_for('dashboard'))
    
    if user not in trip.participants:
        trip.participants.append(user)
        db.session.commit()
        flash(f'Te has unido al viaje a {trip.destination}!', 'success')
    else:
        flash('Ya estás unido a este viaje.', 'info')
    
    return redirect(url_for('dashboard'))

@app.route('/cancel_trip/<int:trip_id>')
def cancel_trip(trip_id):
    if 'user_id' not in session:
        flash('Por favor inicia sesión para cancelar un viaje.', 'error')
        return redirect(url_for('login'))
    
    trip = Trip.query.get_or_404(trip_id)
    user = User.query.get(session['user_id'])
    
    if user in trip.participants:
        trip.participants.remove(user)
        db.session.commit()
        flash(f'Has cancelado tu participación en el viaje a {trip.destination}.', 'success')
    else:
        flash('No estás unido a este viaje.', 'error')
    
    return redirect(url_for('dashboard'))

@app.route('/edit_trip/<int:trip_id>', methods=['GET', 'POST'])
def edit_trip(trip_id):
    if 'user_id' not in session:
        flash('Por favor inicia sesión para editar un viaje.', 'error')
        return redirect(url_for('login'))
    
    trip = Trip.query.get_or_404(trip_id)
    
    if trip.creator_id != session['user_id']:
        flash('Solo puedes editar tus propios viajes.', 'error')
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        destination = request.form['destination']
        start_date_str = request.form['start_date']
        end_date_str = request.form['end_date']
        notes = request.form['notes']
        
        # Validaciones
        errors = []
        
        if not destination:
            errors.append('El destino es obligatorio.')
        
        if not start_date_str:
            errors.append('La fecha de inicio es obligatoria.')
        
        if not end_date_str:
            errors.append('La fecha de fin es obligatoria.')
        
        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('edit_trip.html', trip=trip)
        
        try:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
            
            if start_date >= end_date:
                flash('La fecha de fin debe ser posterior a la fecha de inicio.', 'error')
                return render_template('edit_trip.html', trip=trip)
            
            if start_date < date.today():
                flash('La fecha de inicio no puede ser en el pasado.', 'error')
                return render_template('edit_trip.html', trip=trip)
                
        except ValueError:
            flash('Formato de fecha inválido. Use YYYY-MM-DD.', 'error')
            return render_template('edit_trip.html', trip=trip)
        
        # Actualizar el viaje
        trip.destination = destination
        trip.start_date = start_date
        trip.end_date = end_date
        trip.notes = notes
        
        db.session.commit()
        flash('Viaje actualizado exitosamente!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('edit_trip.html', trip=trip)

@app.route('/delete_trip/<int:trip_id>')
def delete_trip(trip_id):
    if 'user_id' not in session:
        flash('Por favor inicia sesión para eliminar un viaje.', 'error')
        return redirect(url_for('login'))
    
    trip = Trip.query.get_or_404(trip_id)
    
    if trip.creator_id != session['user_id']:
        flash('Solo puedes eliminar tus propios viajes.', 'error')
        return redirect(url_for('dashboard'))
    
    db.session.delete(trip)
    db.session.commit()
    flash(f'El viaje a {trip.destination} ha sido eliminado.', 'success')
    
    return redirect(url_for('dashboard'))

@app.route('/add_favorite/<int:trip_id>')
def add_favorite(trip_id):
    if 'user_id' not in session:
        flash('Por favor inicia sesión para agregar a favoritos.', 'error')
        return redirect(url_for('login'))
    
    user = User.query.get(session['user_id'])
    trip = Trip.query.get_or_404(trip_id)
    
    if trip not in user.trips_favorited:
        user.trips_favorited.append(trip)
        db.session.commit()
        flash(f'Viaje a {trip.destination} agregado a favoritos.', 'success')
    else:
        flash('Este viaje ya está en tus favoritos.', 'info')
    
    return redirect(url_for('dashboard'))

@app.route('/remove_favorite/<int:trip_id>')
def remove_favorite(trip_id):
    if 'user_id' not in session:
        flash('Por favor inicia sesión para quitar de favoritos.', 'error')
        return redirect(url_for('login'))
    
    user = User.query.get(session['user_id'])
    trip = Trip.query.get_or_404(trip_id)
    
    if trip in user.trips_favorited:
        user.trips_favorited.remove(trip)
        db.session.commit()
        flash(f'Viaje a {trip.destination} quitado de favoritos.', 'success')
    else:
        flash('Este viaje no está en tus favoritos.', 'info')
    
    return redirect(url_for('dashboard'))

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect(url_for('login') + '?logout=success')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)