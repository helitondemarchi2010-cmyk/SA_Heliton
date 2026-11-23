import sqlite3
from flask import Flask, request, redirect, render_template_string, url_for

app = Flask(__name__)
DB = 'hospital.db'

def conectar():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def iniciar_banco():
    with conectar() as conn:
        conn.executescript('''
            CREATE TABLE IF NOT EXISTS pacientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL, cpf TEXT UNIQUE NOT NULL, alergias TEXT
            );
            CREATE TABLE IF NOT EXISTS medicos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL, especialidade TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS consultas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                id_paciente INTEGER, id_medico INTEGER, data_hora TEXT,
                diagnostico TEXT DEFAULT 'Pendente',
                FOREIGN KEY(id_paciente) REFERENCES pacientes(id),
                FOREIGN KEY(id_medico) REFERENCES medicos(id)
            );
        ''')

HTML = '''
<!doctype html>
<html lang='pt-br'>
<head>
    <meta charset='utf-8'>
    <title>Hospital</title>
    <!-- Ligação correta do CSS externo via Flask -->
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <h2>Sistema Hospitalar (CRUD)</h2>
    {% if erro %}<p style='color:red;'><b>{{ erro }}</b></p>{% endif %}

    <form action='/paciente' method='post'>
        <b>Novo Paciente:</b>
        <input name='nome' placeholder='Nome' required>
        <input name='cpf' placeholder='CPF' required>
        <input name='alergias' placeholder='Alergias'>
        <button>Salvar</button>
    </form><br>

    <form action='/medico' method='post'>
        <b>Novo Médico:</b>
        <input name='nome' placeholder='Nome' required>
        <input name='especialidade' placeholder='Especialidade' required>
        <button>Salvar</button>
    </form><br>

    <form action='/agendar' method='post'>
        <b>Agendar Consulta:</b>
        <select name='id_paciente'>{% for p in pacientes %}<option value='{{p.id}}'>{{p.nome}}</option>{% endfor %}</select>
        <select name='id_medico'>{% for m in medicos %}<option value='{{m.id}}'>{{m.nome}} ({{m.especialidade}})</option>{% endfor %}</select>
        <input type='datetime-local' name='data_hora' required>
        <button>Agendar</button>
    </form>

    <h3>Agenda & Prontuário</h3>
    <table border='1' width='100%' cellpadding='5' style='border-collapse:collapse;'>
        <tr><th>Data</th><th>Paciente (Alergias)</th><th>Médico</th><th>Diagnóstico</th><th>Ação</th></tr>
        {% for c in consultas %}
        <tr>
            <td>{{ c.data_hora }}</td>
            <td>{{ c.paciente }} ({{ c.alergias or 'Nenhuma' }})</td>
            <td>{{ c.medico }}</td>
            <td>{{ c.diagnostico }}</td>
            <td>
                <form action='/atender/{{c.id}}' method='post' style='display:inline;'>
                    <input name='diagnostico' placeholder='Diagnóstico' size='12' required>
                    <button>Salvar</button>
                </form>
                <a href='/excluir/{{c.id}}'>X</a>
            </td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
'''

@app.route('/')
def index():
    with conectar() as conn:
        pacientes = conn.execute('SELECT * FROM pacientes').fetchall()
        medicos = conn.execute('SELECT * FROM medicos').fetchall()
        consultas = conn.execute('''
            SELECT c.id, c.data_hora, c.diagnostico, p.nome AS paciente, p.alergias, m.nome AS medico
            FROM consultas c
            JOIN pacientes p ON c.id_paciente = p.id
            JOIN medicos m ON c.id_medico = m.id
        ''').fetchall()
    return render_template_string(HTML, pacientes=pacientes, medicos=medicos, consultas=consultas, erro=request.args.get('erro'))

@app.route('/paciente', methods=['POST'])
def add_paciente():
    try:
        with conectar() as conn:
            conn.execute('INSERT INTO pacientes (nome, cpf, alergias) VALUES (?, ?, ?)',
                         (request.form['nome'], request.form['cpf'], request.form['alergias']))
        return redirect('/')
    except sqlite3.IntegrityError:
        return redirect('/?erro=CPF+ja+cadastrado')

@app.route('/medico', methods=['POST'])
def add_medico():
    with conectar() as conn:
        conn.execute('INSERT INTO medicos (nome, especialidade) VALUES (?, ?)',
                     (request.form['nome'], request.form['especialidade']))
    return redirect('/')

@app.route('/agendar', methods=['POST'])
def agendar():
    with conectar() as conn:
        conn.execute('INSERT INTO consultas (id_paciente, id_medico, data_hora) VALUES (?, ?, ?)',
                     (request.form['id_paciente'], request.form['id_medico'], request.form['data_hora']))
    return redirect('/')

@app.route('/atender/<int:id>', methods=['POST'])    
def atender(id):
    with conectar() as conn:
        conn.execute('UPDATE consultas SET diagnostico = ? WHERE id = ?', (request.form['diagnostico'], id))
    return redirect('/')

@app.route('/excluir/<int:id>')
def excluir(id):
    with conectar() as conn:
        conn.execute('DELETE FROM consultas WHERE id = ?', (id,))
    return redirect('/')

if __name__ == '__main__':
    iniciar_banco()
    app.run(debug=True)