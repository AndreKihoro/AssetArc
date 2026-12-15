"""AssetArc entry point.

Run locally with ``python app.py``. In production (Render, Docker) use
gunicorn: ``gunicorn app:app`` -- see the Procfile / Dockerfile.
"""

import os

from flask import Flask, jsonify, render_template, request

import assets
import config
from routes import main as main_blueprint
from scheduler import start_scheduler


def create_app():
    app = Flask(__name__)
    app.register_blueprint(main_blueprint)

    @app.errorhandler(404)
    def not_found(_error):
        if request.path.startswith(("/chart-data/", "/api/")):
            return jsonify({"error": "not found"}), 404
        return (
            render_template(
                "404.html",
                crypto_assets=assets.CRYPTO,
                stock_assets=assets.STOCKS,
                search_assets=assets.searchable_assets(),
            ),
            404,
        )

    return app


app = create_app()

if __name__ == "__main__":
    # Start the refresh job here (not at import) so WSGI workers don't
    # each spawn one. The Flask debug reloader runs the script in a
    # parent process first; WERKZEUG_RUN_MAIN marks the real child.
    in_reloader_child = os.environ.get("WERKZEUG_RUN_MAIN") == "true"
    if config.ENABLE_SCHEDULER or not config.FLASK_DEBUG or in_reloader_child:
        start_scheduler()
    app.run(host=config.HOST, port=config.PORT, debug=config.FLASK_DEBUG)
