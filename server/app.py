from flask import Flask, make_response, request
from flask_migrate import Migrate
from models import db, Workout, Exercise

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)
db.init_app(app)

@app.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = [w.id for w in Workout.query.all()]
    return make_response({"workouts": workouts}, 200)

if __name__ == '__main__':
    app.run(port=5555, debug=True)