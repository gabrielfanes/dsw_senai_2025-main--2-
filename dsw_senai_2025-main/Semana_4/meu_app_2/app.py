import os
from datetime import date
from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, DateField, SelectField
from wtforms.validators import DataRequired, Email, ValidationError

# --- Configuração da Aplicação Flask ---
app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)


# --- Definição do Formulário com WTForms ---
class EventoForm(FlaskForm):
    """Define os campos e validadores para o formulário de evento."""

    nome_evento = StringField(
        'Nome do Evento',
        validators=[DataRequired(message="O nome do evento é obrigatório.")]
    )

    data_evento = DateField(
        'Data do Evento',
        format='%Y-%m-%d',
        validators=[DataRequired(message="A data do evento é obrigatória.")]
    )

    organizador = StringField(
        'Nome do Organizador',
        validators=[DataRequired(message="O organizador é obrigatório.")]
    )

    email = StringField(
        'E-mail',
        validators=[
            DataRequired(message="O campo e-mail é obrigatório."),
            Email(message="Por favor, insira um e-mail válido.")
        ]
    )

    tipo_evento = SelectField(
        'Tipo do Evento',
        choices=[("Palestra", "Palestra"),
                 ("Workshop", "Workshop"),
                 ("Meetup", "Meetup"),
                 ("Outro", "Outro")],
        validators=[DataRequired(message="Selecione um tipo de evento.")]
    )

    descricao = TextAreaField('Descrição do Evento')

    enviar = SubmitField('Cadastrar Evento')

    # --- Validador Personalizado ---
    def validate_data_evento(self, field):
        if field.data < date.today():
            raise ValidationError("A data do evento não pode estar no passado.")

    # --- Validação Condicional ---
    def validate_descricao(self, field):
        if self.tipo_evento.data == "Outro" and not field.data.strip():
            raise ValidationError("A descrição é obrigatória quando o tipo do evento é 'Outro'.")


# --- Definição de um Objeto para Simulação ---
class Usuario:
    def __init__(self, nome_evento, data_evento, organizador, email, descricao=""):
        self.nome_evento = nome_evento
        self.data_evento = data_evento
        self.organizador = organizador
        self.email = email
        self.descricao = descricao


# --- Rotas da Aplicação ---
@app.route("/")
def index():
    return render_template('index.html')


@app.route("/vazio", methods=['GET', 'POST'])
def formulario_vazio():
    """Cenário 1: Formulário Vazio."""
    form = EventoForm()
    if form.validate_on_submit():
        nome_evento = form.nome_evento.data
        return render_template('sucesso.html', nome_usuario=nome_evento)

    return render_template(
        'formulario.html',
        form=form,
        title="1. Formulário Vazio"
    )


@app.route("/via-argumentos", methods=['GET', 'POST'])
def formulario_via_argumentos():
    """Cenário 2: Formulário Preenchido via Argumentos."""
    form = EventoForm()
    if form.validate_on_submit():
        nome_evento = form.nome_evento.data
        return render_template('sucesso.html', nome_usuario=nome_evento)

    elif not form.is_submitted():
        dados_iniciais = {
            'nome_evento': 'Semana da Tecnologia',
            'data_evento': date.today(),
            'organizador': 'João da Silva',
            'email': 'joao.silva@email.com',
            'tipo_evento': 'Palestra',
            'descricao': 'Evento preenchido automaticamente por argumentos.'
        }
        form = EventoForm(**dados_iniciais)

    return render_template(
        'formulario.html',
        form=form,
        title="2. Formulário Preenchido via Argumentos"
    )


@app.route("/via-objeto", methods=['GET', 'POST'])
def formulario_via_objeto():
    """Cenário 3: Formulário Preenchido via Objeto."""
    form = EventoForm()

    if form.validate_on_submit():
        nome_evento = form.nome_evento.data
        return render_template('sucesso.html', nome_usuario=nome_evento)

    elif not form.is_submitted():
        usuario_mock = Usuario(
            nome_evento="Encontro de Desenvolvedores",
            data_evento=date.today(),
            organizador="Maria Oliveira",
            email="maria.o@email.net",
            descricao="Um evento de exemplo vindo de um objeto."
        )
        form = EventoForm(obj=usuario_mock)

    return render_template(
        'formulario.html',
        form=form,
        title="3. Formulário Preenchido via Objeto"
    )


# --- Execução da Aplicação ---
if __name__ == '__main__':
    app.run(debug=True)
