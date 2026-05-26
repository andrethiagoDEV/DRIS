from flask import Blueprint
from flask import render_template

admin_bp = Blueprint(
    "admin",
    __name__
)


@admin_bp.route(
    "/dashboard"
)
def dashboard():

    return render_template(
        "admin/dashboard.html"
    )