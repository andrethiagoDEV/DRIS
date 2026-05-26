from flask import Blueprint
from flask import render_template

paciente_bp = Blueprint(
    "paciente",
    __name__
)


@paciente_bp.route(
    "/consulta"
)
def consulta():

    return render_template(
        "paciente/consulta.html"
    )