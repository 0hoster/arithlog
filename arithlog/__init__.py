from flask import Flask, render_template

from arithlog.settings import config


def create_app(config_name):
    app = Flask('arithlog')
    app.config.from_object(config[config_name])

    @app.route('/')
    def home():
        return render_template("home.html")

    return app
