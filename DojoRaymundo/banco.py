import sqlite3

# 1. Conecta ao banco de dados (cria o arquivo 'dojo.db' se não existir)
conexao = sqlite3.connect("dojo.db")

# 2. Cria um cursor para executar comandos
cursor = conexao.cursor()

# --- Tabela ALUNO ---
cursor.execute('''
CREATE TABLE IF NOT EXISTS ALUNO (
    id_aluno INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    data_nascimento TEXT,
    faixa TEXT,
    email TEXT UNIQUE,
    telefone TEXT,
    data_matricula TEXT DEFAULT (date('now'))
);
''')

# --- Tabela INSTRUTOR ---
cursor.execute('''
CREATE TABLE IF NOT EXISTS INSTRUTOR (
    id_instrutor INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    faixa TEXT,
    bio TEXT,
    foto BLOB
);
''')

# --- Tabela MODALIDADE ---
cursor.execute('''
CREATE TABLE IF NOT EXISTS MODALIDADE (
    id_modalidade INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    descricao TEXT,
    faixa_etaria TEXT
);
''')

# --- Tabela CONTATO ---
cursor.execute('''
CREATE TABLE IF NOT EXISTS CONTATO (
    id_contato INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    email TEXT,
    telefone TEXT,
    mensagem TEXT,
    data_envio TEXT DEFAULT (date('now'))
);
''')

# 3. Salva as alterações no banco
conexao.commit()

# 4. Fecha a conexão
conexao.close()