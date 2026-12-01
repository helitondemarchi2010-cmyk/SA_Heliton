import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SECRET_KEY'] = 'chave-secreta-hospital-segura'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ==========================================
# MODELOS (DATABASE & ORM)
# ==========================================
class Paciente(db.Model):
    __tablename__ = 'pacientes'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    cpf = db.Column(db.String(14), unique=True, nullable=False)
    alergias = db.Column(db.String(200), default='Nenhuma')
    consultas = db.relationship('Consulta', backref='paciente_ref', cascade='all, delete-orphan')

class Medico(db.Model):
    __tablename__ = 'medicos'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    especialidade = db.Column(db.String(100), nullable=False)
    consultas = db.relationship('Consulta', backref='medico_ref', cascade='all, delete-orphan')

class Consulta(db.Model):
    __tablename__ = 'consultas'
    id = db.Column(db.Integer, primary_key=True)
    id_paciente = db.Column(db.Integer, db.ForeignKey('pacientes.id'), nullable=False)
    id_medico = db.Column(db.Integer, db.ForeignKey('medicos.id'), nullable=False)
    data_hora = db.Column(db.String(30), nullable=False)
    diagnostico = db.Column(db.String(300), default='Pendente')

# ==========================================
# ROTAS / CRUD
# ==========================================
@app.route('/')
def index():
    pacientes = Paciente.query.order_by(Paciente.nome).all()
    medicos = Medico.query.order_by(Medico.nome).all()
    consultas = Consulta.query.all()
    return render_template('index.html', pacientes=pacientes, medicos=medicos, consultas=consultas)

@app.route('/paciente/novo', methods=['POST'])
def add_paciente():
    nome = request.form.get('nome')
    cpf = request.form.get('cpf')
    alergias = request.form.get('alergias') or 'Nenhuma'
    
    if Paciente.query.filter_by(cpf=cpf).first():
        flash('Erro: Este CPF já está cadastrado no sistema!', 'danger')
        return redirect(url_for('index'))
    
    novo = Paciente(nome=nome, cpf=cpf, alergias=alergias)
    db.session.add(novo)
    db.session.commit()
    flash('Paciente cadastrado com sucesso!', 'success')
    return redirect(url_for('index'))

@app.route('/paciente/editar/<int:id>', methods=['POST'])
def editar_paciente(id):
    p = Paciente.query.get_or_404(id)
    p.nome = request.form.get('nome')
    p.cpf = request.form.get('cpf')
    p.alergias = request.form.get('alergias')
    db.session.commit()
    flash('Dados do paciente atualizados com sucesso!', 'success')
    return redirect(url_for('index'))

@app.route('/paciente/excluir/<int:id>')
def excluir_paciente(id):
    p = Paciente.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    flash('Paciente excluído com sucesso!', 'success')
    return redirect(url_for('index'))

@app.route('/medico/novo', methods=['POST'])
def add_medico():
    nome = request.form.get('nome')
    especialidade = request.form.get('especialidade')
    novo = Medico(nome=nome, especialidade=especialidade)
    db.session.add(novo)
    db.session.commit()
    flash('Médico cadastrado com sucesso!', 'success')
    return redirect(url_for('index'))

@app.route('/medico/excluir/<int:id>')
def excluir_medico(id):
    m = Medico.query.get_or_404(id)
    db.session.delete(m)
    db.session.commit()
    flash('Médico excluído com sucesso!', 'success')
    return redirect(url_for('index'))

@app.route('/consulta/agendar', methods=['POST'])
def agendar_consulta():
    id_paciente = request.form.get('id_paciente')
    id_medico = request.form.get('id_medico')
    data_hora = request.form.get('data_hora')
    
    nova = Consulta(id_paciente=id_paciente, id_medico=id_medico, data_hora=data_hora)
    db.session.add(nova)
    db.session.commit()
    flash('Consulta agendada com sucesso!', 'success')
    return redirect(url_for('index'))

@app.route('/consulta/atender/<int:id>', methods=['POST'])
def atender_consulta(id):
    c = Consulta.query.get_or_404(id)
    c.diagnostico = request.form.get('diagnostico')
    db.session.commit()
    flash('Diagnóstico registrado com sucesso!', 'success')
    return redirect(url_for('index'))

@app.route('/consulta/excluir/<int:id>')
def excluir_consulta(id):
    c = Consulta.query.get_or_404(id)
    db.session.delete(c)
    db.session.commit()
    flash('Consulta cancelada/excluída com sucesso!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)