from flask import Blueprint
from flask import render_template

from auth.forms import LoginForm


auth_bp = Blueprint(
    "auth",
    __name__
)


@auth_bp.route(
    "/",
    methods=["GET","POST"]
)
def login():

    form = LoginForm()

    return render_template(
        "auth/login.html",
        form=form
    )