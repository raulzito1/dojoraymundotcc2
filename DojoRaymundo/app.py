from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os




def ligar_banco():

    banco = sqlite3.connect("dojo.db")

    banco.row_factory = sqlite3.Row
    return banco



app = Flask(__name__)




@app.route('/')
def index():

    return render_template('index.html')


@app.route('/home')
def home():

    return render_template('home.html')


@app.route('/sobre')
def sobre():
    return render_template('sobre.html')


@app.route('/modalidades')
def modalidades():

    return render_template('modalidades.html')


@app.route('/mestres')
def mestres():

    return render_template('mestres.html')


@app.route('/inscricao')
def inscricao():

    return render_template('iscrição.html')



@app.route('/login/admin')
def login_admin():
    return render_template('loginAdim.html')


@app.route('/login/aluno')
def login_aluno():
    return render_template('loginAluno.html')


@app.route('/matricula', methods=["GET", "POST"])
def matricula():
    if request.method == "POST":
        nome = request.form["nome"]
        data_nascimento = request.form["data_nascimento"]
        faixa = request.form["faixa"]
        email = request.form["email"]
        telefone = request.form["telefone"]

        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            "INSERT INTO ALUNO (nome, data_nascimento, faixa, email, telefone) VALUES (?, ?, ?, ?, ?)",
            (nome, data_nascimento, faixa, email, telefone)
        )
        banco.commit()
        banco.close()

        return redirect(url_for('contato_sucesso'))

    return render_template('matricula.html')


# @app.route('/alunos/exibir')
# def exibir_alunos():
#
#     return redirect(url_for('admin_dashboard'))

@app.route('/matriculas/enviado')
def aluno_sucesso():
    return render_template('contato_sucesso.html')



@app.route('/contato2')
def contato2():

    return (render_template('contato.html'))


@app.route('/instrutor', methods=["GET", "POST"])
def instrutor():
    if request.method == "POST":
        nome = request.form["nome"]
        faixa = request.form["faixa"]
        bio = request.form["bio"]

        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            "INSERT INTO INSTRUTOR (nome, faixa, bio) VALUES (?, ?, ?)",
            (nome, faixa, bio)
        )
        banco.commit()
        banco.close()
        return redirect(url_for('contato_sucesso'))

    return render_template('instrutor.html')


@app.route('/instrutores/exibir')
def exibir_instrutores():
    return redirect(url_for('admin_dashboard'))



@app.route('/modalidade/cadastrar', methods=["GET", "POST"])
def modalidade_cadastrar():
    if request.method == "POST":
        nome = request.form["nome"]
        descricao = request.form["descricao"]
        faixa_etaria = request.form["faixa_etaria"]

        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            "INSERT INTO MODALIDADE (nome, descricao, faixa_etaria) VALUES (?, ?, ?)",
            (nome, descricao, faixa_etaria)
        )
        banco.commit()
        banco.close()
        return redirect(url_for('contato_sucesso'))

    return render_template('modalidade.html')


@app.route('/modalidades/exibir')
def exibir_modalidades():
    return redirect(url_for('admin_dashboard'))



@app.route('/contato', methods=["GET", "POST"])
def contato():
    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        telefone = request.form["telefone"]
        mensagem = request.form["mensagem"]

        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            "INSERT INTO CONTATO (nome, email, telefone, mensagem) VALUES (?, ?, ?, ?)",
            (nome, email, telefone, mensagem)
        )
        banco.commit()
        banco.close()
        return redirect(url_for('contato_sucesso'))

    return render_template('contatomatriculs.html')


@app.route('/contato/enviado')
def contato_sucesso():
    return render_template('contato_sucesso.html')




@app.route('/admin/login', methods=['POST'])
def admin_login():

    return redirect(url_for('admin_dashboard'))


@app.route('/adminDashboard')
def admin_dashboard():
    banco = ligar_banco()
    cursor = banco.cursor()

    cursor.execute("SELECT * FROM ALUNO ORDER BY nome")
    alunos = cursor.fetchall()
    cursor.execute("SELECT * FROM INSTRUTOR ORDER BY nome")
    instrutores = cursor.fetchall()
    cursor.execute("SELECT * FROM MODALIDADE ORDER BY nome")
    modalidades = cursor.fetchall()
    cursor.execute("SELECT * FROM CONTATO ORDER BY data_envio DESC")
    contatos = cursor.fetchall()

    banco.close()

    return render_template(
        "painelAdm.html",
        alunos=alunos,
        instrutores=instrutores,
        modalidades=modalidades,
        contatos=contatos
    )




@app.route('/aluno/excluir/<int:id>')
def excluir_aluno(id):

    banco = ligar_banco()
    cursor = banco.cursor()

    cursor.execute("DELETE FROM ALUNO WHERE id_aluno = ?", (id,))
    banco.commit()
    banco.close()

    return redirect(url_for('admin_dashboard'))


@app.route('/aluno/editar/<int:id>', methods=['GET'])
def editar_aluno(id):

    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM ALUNO WHERE id_aluno = ?", (id,))
    aluno = cursor.fetchone()
    banco.close()

    if aluno:

        return render_template('editaraluno.html', aluno=aluno)
    else:

        return redirect(url_for('admin_dashboard'))


@app.route('/aluno/salvar/<int:id>', methods=['POST'])
def salvar_aluno(id):

    if request.method == "POST":

        nome = request.form["nome"]
        data_nascimento = request.form["data_nascimento"]
        faixa = request.form["faixa"]
        email = request.form["email"]
        telefone = request.form["telefone"]

        banco = ligar_banco()
        cursor = banco.cursor()

        cursor.execute(
            """
            UPDATE ALUNO 
            SET nome = ?, data_nascimento = ?, faixa = ?, email = ?, telefone = ?
            WHERE id_aluno = ?
            """,
            (nome, data_nascimento, faixa, email, telefone, id)
        )
        banco.commit()
        banco.close()

        return redirect(url_for('admin_dashboard'))


@app.route('/instrutor/excluir/<int:id>')
def excluir_instrutor(id):

    banco = ligar_banco()
    cursor = banco.cursor()

    cursor.execute("DELETE FROM INSTRUTOR WHERE id_instrutor = ?", (id,))
    banco.commit()
    banco.close()
    return redirect(url_for('admin_dashboard'))


@app.route('/instrutor/editar/<int:id>', methods=['GET'])
def editar_instrutor(id):

    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM INSTRUTOR WHERE id_instrutor = ?", (id,))
    instrutor = cursor.fetchone()
    banco.close()

    if instrutor:

        return render_template('editar_instrutor.html', instrutor=instrutor)
    else:
        return redirect(url_for('admin_dashboard'))


@app.route('/instrutor/salvar/<int:id>', methods=['POST'])
def salvar_instrutor(id):

    if request.method == "POST":
        nome = request.form["nome"]
        faixa = request.form["faixa"]
        bio = request.form["bio"]

        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            """
            UPDATE INSTRUTOR 
            SET nome = ?, faixa = ?, bio = ?
            WHERE id_instrutor = ?
            """,
            (nome, faixa, bio, id)
        )
        banco.commit()
        banco.close()

    return redirect(url_for('admin_dashboard'))



@app.route('/modalidade/excluir/<int:id>')
def excluir_modalidade(id):

    banco = ligar_banco()
    cursor = banco.cursor()

    cursor.execute("DELETE FROM MODALIDADE WHERE id_modalidade = ?", (id,))
    banco.commit()
    banco.close()
    return redirect(url_for('admin_dashboard'))


@app.route('/modalidade/editar/<int:id>', methods=['GET'])
def editar_modalidade(id):

    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM MODALIDADE WHERE id_modalidade = ?", (id,))
    modalidade = cursor.fetchone()
    banco.close()

    if modalidade:

        return render_template('editar_modalidade.html', modalidade=modalidade)
    else:
        return redirect(url_for('admin_dashboard'))


@app.route('/modalidade/salvar/<int:id>', methods=['POST'])
def salvar_modalidade(id):

    if request.method == "POST":
        nome = request.form["nome"]
        descricao = request.form["descricao"]
        faixa_etaria = request.form["faixa_etaria"]

        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            """
            UPDATE MODALIDADE 
            SET nome = ?, descricao = ?, faixa_etaria = ?
            WHERE id_modalidade = ?
            """,
            (nome, descricao, faixa_etaria, id)
        )
        banco.commit()
        banco.close()

    return redirect(url_for('admin_dashboard'))




@app.route('/contato/excluir/<int:id>')
def excluir_contato(id):

    banco = ligar_banco()
    cursor = banco.cursor()

    cursor.execute("DELETE FROM CONTATO WHERE id_contato = ?", (id,))
    banco.commit()
    banco.close()
    return redirect(url_for('admin_dashboard'))



if __name__ == '__main__':
    app.run(debug=True)