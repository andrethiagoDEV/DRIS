from flask import Flask

from auth.routes import auth_bp
from admin.routes import admin_bp
from medico.routes import medico_bp
from paciente.routes import paciente_bp


app = Flask(__name__)

app.config["SECRET_KEY"] = "dris123"


# Registrar Blueprints

app.register_blueprint(
    auth_bp
)

app.register_blueprint(
    admin_bp,
    url_prefix="/admin"
)

app.register_blueprint(
    medico_bp,
    url_prefix="/medico"
)

app.register_blueprint(
    paciente_bp,
    url_prefix="/paciente"
)


if __name__=="__main__":

    app.run(
        debug=True
    )