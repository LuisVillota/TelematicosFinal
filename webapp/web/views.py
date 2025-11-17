from flask import Flask, render_template, Response
from users.controllers.user_controller import user_controller
from users.models.db import db
from config import Config
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST, Counter

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()

app.register_blueprint(user_controller)

# -----------------------------
# Métricas Prometheus
# -----------------------------
REQUEST_COUNTER = Counter('webapp_requests_total', 'Total requests received')

@app.before_request
def before_request():
    REQUEST_COUNTER.inc()  # Incrementa contador en cada request

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

# -----------------------------
# Rutas de la aplicación
# -----------------------------
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/edit/<string:id>')
def edit_user(id):
    return render_template('edit.html', id=id)

if __name__ == '__main__':
    app.run(host='0.0.0.0')