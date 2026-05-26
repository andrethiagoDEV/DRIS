from flask import Blueprint
from flask import render_template

medico_bp = Blueprint(
    "medico",
    __name__
)


@medico_bp.route(
    "/dashboard"
)
def dashboard():

    return render_template(
        "medico/dashboard.html"
    )