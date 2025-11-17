from web.views import app

if __name__ == '__main__':
    app.run(host='0.0.0.0')

from flask import Response
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)
