import sqlite3

# Conexão com o banco
conn = sqlite3.connect("biblioteca.db")
cursor = conn.cursor()

# 1 - CREATE: Criação das tabelas
cursor.execute("""
CREATE TABLE IF NOT EXISTS autores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    nacionalidade TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    ano INTEGER,
    id_autor INTEGER,
    FOREIGN KEY (id_autor) REFERENCES autores(id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS emprestimos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_livro INTEGER,
    nome_aluno TEXT,
    data_emprestimo TEXT,
    data_devolucao TEXT,
    FOREIGN KEY (id_livro) REFERENCES livros(id)
)
""")

# 2 - INSERT: Inserir dados
#cursor.execute("INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)", ("Machado de Assis", "Brasileiro"))
#cursor.execute("INSERT INTO livros (titulo, ano, id_autor) VALUES (?, ?, ?)", ("Dom Casmurro", 1899, 1))
cursor.execute ("DELETE FROM autores WHERE id = 2;")
cursor.execute ("DELETE FROM autores WHERE id = 3;")

cursor.execute ("DELETE FROM livros WHERE id = 2;")
cursor.execute ("DELETE FROM livros WHERE id = 3;")


# Inserindo mais autores
#cursor.execute("INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)", ("José Saramago", "Português"))
#cursor.execute("INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)", ("Clarice Lispector", "Brasileira"))

# Inserindo mais livros
#cursor.execute("INSERT INTO livros (titulo, ano, id_autor) VALUES (?, ?, ?)", ("Ensaio sobre a cegueira", 1995, 2))
#cursor.execute("INSERT INTO livros (titulo, ano, id_autor) VALUES (?, ?, ?)", ("A Hora da Estrela", 1977, 3))

# Atualizar a data de devolução do empréstimo com id 1
#cursor.execute("UPDATE emprestimos SET data_devolucao = ? WHERE id = ?", ("2025-10-01", 1))

#cursor.execute("""
#SELECT livros.titulo 
#FROM emprestimos 
#JOIN livros ON emprestimos.id_livro = livros.id 
#WHERE nome_aluno = ?
#""", ("João",))
print(cursor.fetchall())

cursor.execute("DELETE FROM emprestimos WHERE id = ?", (1,))









# 👉 TAREFA: Inserir mais autores e livros

# 3 - UPDATE: Atualizar a data de devolução de um livro
# 👉 COMPLETE:
# cursor.execute("UPDATE emprestimos SET data_devolucao = ? WHERE id = ?", (..., ...))

# 4 - SELECT: Consultar os livros emprestados por um aluno
# 👉 COMPLETE:
# cursor.execute("SELECT ... FROM ... WHERE nome_aluno = ?", (...,))
# print(cursor.fetchall())

# 5 - DELETE: Remover um empréstimo concluído
# 👉 COMPLETE:
# cursor.execute("DELETE FROM ... WHERE id = ?", (...,))

conn.commit()
conn.close()