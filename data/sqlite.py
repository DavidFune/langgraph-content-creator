import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver

# Inicializa o banco de dados para os checkpoints
conn = sqlite3.connect("checkpoints.db", check_same_thread=False)
memory = SqliteSaver(conn)