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


# ======================================
# USUÁRIOS TEMPORÁRIOS
# ======================================

usuarios = [

    {
        "email":"master@dris.com",
        "senha":"123456",
        "tipo":"admin_master"
    },

    {
        "email":"admin@dris.com",
        "senha":"123456",
        "tipo":"admin"
    },

    {
        "email":"medico@dris.com",
        "senha":"123456",
        "tipo":"medico"
    },

    {
        "email":"paciente@dris.com",
        "senha":"123456",
        "tipo":"paciente"
    }

]


# ======================================
# LOGIN
# ======================================

@auth_bp.route(
    "/",
    methods=["GET","POST"]
)

def login():

    form = LoginForm()

    if form.validate_on_submit():

        email = form.email.data
        senha = form.senha.data


        usuario = next(

            (
                u
                for u in usuarios

                if
                u["email"]==email
                and
                u["senha"]==senha
            ),

            None

        )


        if usuario:


            if usuario["tipo"]=="admin_master":

                return redirect(
                    url_for(
                        "admin.dashboard"
                    )
                )


            elif usuario["tipo"]=="admin":

                return redirect(
                    url_for(
                        "admin.dashboard"
                    )
                )


            elif usuario["tipo"]=="medico":

                return redirect(
                    url_for(
                        "medico.dashboard"
                    )
                )


            elif usuario["tipo"]=="paciente":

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