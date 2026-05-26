from flask import Blueprint
from flask import render_template
from flask import redirect
from flask import url_for
from flask import flash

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


    if form.validate_on_submit():

        email = form.email.data
        senha = form.senha.data


        # LOGIN TEMPORÁRIO

        if (
            email=="admin@dris.com"
            and
            senha=="123456"
        ):

            return redirect(
                url_for(
                    "admin.dashboard"
                )
            )


        elif (
            email=="medico@dris.com"
            and
            senha=="123456"
        ):

            return redirect(
                url_for(
                    "medico.dashboard"
                )
            )


        elif (
            email=="paciente@dris.com"
            and
            senha=="123456"
        ):

            return redirect(
                url_for(
                    "paciente.consulta"
                )
            )


        flash(
            "Email ou senha inválidos",
            "danger"
        )


    return render_template(
        "auth/login.html",
        form=form
    )