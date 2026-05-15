from flask import Flask, request, jsonify
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# 🔹 Config do banco MySQL
def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  # XXXXXXXXXXXXX COLOCAR A SENHA XXXXXXXXXXXXX
        database="Escola"
    )

# =========================
# 🔹 CADASTRO
# =========================

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()

    if not data or not data.get("username") or not data.get("senha"):
        return jsonify({"erro": "Preencha username e senha"}), 400

    username = data.get("username")
    senha = generate_password_hash(data.get("senha"))
    tipo = data.get("tipo")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Usuario (username, senha, tipo)
        VALUES (%s, %s, %s)
    """, (username, senha, tipo))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"msg": "Usuário criado"})


# =========================
# 🔹 LOGIN
# =========================

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    username = data.get("username")
    senha = data.get("senha")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT senha FROM Usuario WHERE username=%s", (username,))
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user and check_password_hash(user[0], senha):
        return jsonify({"msg": "Login OK"})
    else:
        return jsonify({"erro": "Usuário ou senha inválidos"}), 401


# =========================
# 🔹 ALTERAR SENHA (com senha atual)
# =========================

@app.route('/reset-senha', methods=['POST'])
def reset_senha():
    data = request.get_json()

    if not data or not data.get("username") or not data.get("senha_atual") or not data.get("nova_senha"):
        return jsonify({"erro": "Preencha todos os campos"}), 400

    username = data.get("username")
    senha_atual = data.get("senha_atual")
    nova_senha = generate_password_hash(data.get("nova_senha"))

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT senha FROM Usuario WHERE username=%s", (username,))
    user = cursor.fetchone()

    if not user or not check_password_hash(user[0], senha_atual):
        cursor.close()
        conn.close()
        return jsonify({"erro": "Senha atual incorreta"}), 401

    cursor.execute("""
        UPDATE Usuario SET senha=%s WHERE username=%s
    """, (nova_senha, username))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"msg": "Senha alterada com sucesso"})


# =========================
# 🔹 ESQUECI A SENHA
# =========================

@app.route('/esqueci-senha', methods=['POST'])
def esqueci_senha():
    data = request.get_json()

    username = data.get("username")
    nova_senha = generate_password_hash(data.get("nova_senha"))

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE Usuario SET senha=%s WHERE username=%s
    """, (nova_senha, username))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"msg": "Senha redefinida"})


# =========================
# 🔹 ALUNOS
# =========================

@app.route('/alunos', methods=['POST'])
def criar_aluno():
    data = request.get_json()

    nome = data.get("nome")
    data_nascimento = data.get("data_nascimento")
    cpf = data.get("cpf")
    status = data.get("status")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Aluno (nome, data_nascimento, cpf, status)
        VALUES (%s, %s, %s, %s)
    """, (nome, data_nascimento, cpf, status))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"msg": "Aluno criado com sucesso"})


@app.route('/alunos', methods=['GET'])
def listar_alunos():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Aluno")
    alunos = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(alunos)


# =========================
# 🔹 RESPONSÁVEL
# =========================

@app.route('/responsaveis', methods=['POST'])
def criar_responsavel():
    data = request.get_json()

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Responsavel (nome, endereco, telefone, email, cpf)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        data.get("nome"),
        data.get("endereco"),
        data.get("telefone"),
        data.get("email"),
        data.get("cpf")
    ))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"msg": "Responsável criado"})


# =========================
# 🔹 VINCULAR ALUNO + RESPONSÁVEL
# =========================

@app.route('/vincular', methods=['POST'])
def vincular():
    data = request.get_json()

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Aluno_Responsavel (id_aluno, id_responsavel)
        VALUES (%s, %s)
    """, (data.get("id_aluno"), data.get("id_responsavel")))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"msg": "Vinculado com sucesso"})


# =========================
# 🔹 FUNCIONARIOS
# =========================

@app.route('/funcionarios', methods=['POST'])
def criar_funcionario():
    data = request.get_json()

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Funcionario (nome, atributos, status)
        VALUES (%s, %s, %s)
    """, (
        data.get("nome"),
        data.get("atributos"),
        data.get("status")
    ))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"msg": "Funcionário criado"})


@app.route('/funcionarios', methods=['GET'])
def listar_funcionarios():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Funcionario")
    funcionarios = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(funcionarios)


# =========================
# 🔹 MATRÍCULA
# =========================

@app.route('/matricula', methods=['POST'])
def matricular():
    data = request.get_json()

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Matricula (id_aluno, id_turma, data_matricula)
        VALUES (%s, %s, %s)
    """, (
        data.get("id_aluno"),
        data.get("id_turma"),
        data.get("data_matricula")
    ))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"msg": "Aluno matriculado"})


# =========================
# 🔹 NOTAS
# =========================

@app.route('/notas', methods=['POST'])
def lancar_nota():
    data = request.get_json()

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Notas (id_aluno, id_disciplina, id_matricula, bimestre, nota)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        data.get("id_aluno"),
        data.get("id_disciplina"),
        data.get("id_matricula"),
        data.get("bimestre"),
        data.get("nota")
    ))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"msg": "Nota lançada"})


@app.route('/notas/<int:id_aluno>', methods=['GET'])
def ver_notas(id_aluno):
    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT * FROM Notas WHERE id_aluno = %s
    """, (id_aluno,))

    notas = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(notas)


# =========================
# 🔹 RODAR
# =========================

@app.route('/')
def home():
    return "API rodando FINALMENTE"


if __name__ == "__main__":
    app.run(debug=True)

    