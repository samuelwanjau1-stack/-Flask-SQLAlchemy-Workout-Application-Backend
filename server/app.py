import os
from flask import Flask, request, make_response
from flask_migrate import Migrate
from marshmallow import Schema, fields, validate
from models import db, Workout, Exercise, WorkoutExercise

app = Flask(__name__)

# ABSOLUTE PATH FIX: Ensures app.db is always in the server folder
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(BASE_DIR, "app.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)
db.init_app(app)

# --- SCHEMAS ---
class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=3))
    category = fields.Str()
    equipment_needed = fields.Bool()

class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Str(required=True)
    duration_minutes = fields.Int(validate=validate.Range(min=1))
    notes = fields.Str()

# --- ROUTES ---
@app.route('/')
def index():
    return "<h1>Workout API is Live!</h1>"

@app.route('/workouts', methods=['GET', 'POST'])
def workouts():
    if request.method == 'GET':
        w_list = Workout.query.all()
        return make_response(WorkoutSchema(many=True).dump(w_list), 200)
    
    data = request.get_json()
    try:
        new_w = Workout(date=data['date'], duration_minutes=data['duration_minutes'], notes=data.get('notes'))
        db.session.add(new_w)
        db.session.commit()
        return make_response(WorkoutSchema().dump(new_w), 201)
    except Exception as e:
        return make_response({"errors": [str(e)]}, 400)

@app.route('/exercises', methods=['GET'])
def get_exercises():
    ex_list = Exercise.query.all()
    return make_response(ExerciseSchema(many=True).dump(ex_list), 200)

if __name__ == '__main__':
    app.run(port=5555, debug=True)