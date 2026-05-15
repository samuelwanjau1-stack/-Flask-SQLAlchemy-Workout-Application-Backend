from app import app
from models import db, Exercise, Workout

with app.app_context():
    print("Clearing database...")
    Exercise.query.delete()
    Workout.query.all() # Trigger load
    Workout.query.delete()
    
    print("Adding sample data...")
    e1 = Exercise(name="Pushups", category="Strength", equipment_needed=False)
    e2 = Exercise(name="Running", category="Cardio", equipment_needed=False)
    
    w1 = Workout(date="2026-05-15", duration_minutes=45, notes="Intense morning session")
    
    db.session.add_all([e1, e2, w1])
    db.session.commit()
    print("Seeding complete!")