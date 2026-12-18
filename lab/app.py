"""
Aplicação de laboratório para estudo de AppSec com o DIO Agent.

Versão corrigida usando consulta SQL parametrizada (mitigando SQL Injection).
"""

import sqlite3


def setup_database() -> sqlite3.Connection:
    """Cria um banco SQLite em memória com um usuário fictício de laboratório."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
        ("admin", "senha-de-lab-123", "administrator"),
    )
    cursor.execute(
        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
        ("estudante", "dio-lab-2026", "student"),
    )
    conn.commit()
    return conn


def login(conn: sqlite3.Connection, username: str, password: str):
    """Autentica um usuário usando consulta SQL parametrizada (segura)."""
    cursor = conn.cursor()
    query = "SELECT id, username, role FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    return cursor.fetchone()


if __name__ == "__main__":
    db = setup_database()
    print("=== Laboratório de Login (SQLite em memória) ===")
    user_input = input("Usuário: ")
    pass_input = input("Senha: ")

    resultado = login(db, user_input, pass_input)
    if resultado:
        print(f"Acesso permitido: id={resultado[0]}, usuário={resultado[1]}, perfil={resultado[2]}")
    else:
        print("Credenciais inválidas.")
    db.close()
