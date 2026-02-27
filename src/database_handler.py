import psycopg2
from psycopg2 import extras
import pandas as pd
from src.utils import log_and_pause
import warnings
"""
O Pandas emitiu um Warning no uso do psycopg2 e recomendou o uso da lib SQLAlchemy
Como nos exemplos do curso foi ensinado com o psycopg2, mantive essa lib e apenas silenciei o 'Warnign'
Mensagem no console:
/src/database_handler.py:83: UserWarning: pandas only supports SQLAlchemy connectable (engine/connection)
or database string URI or sqlite3 DBAPI2 connection. Other DBAPI2 objects are not tested. 
Please consider using SQLAlchemy.
    df_result = pd.read_sql_query(query, self.conn)
"""

class DatabaseHandler:
    """
    Classe responsável pela integração com o PostgreSQL (Neon).
    Gerencia conexão, criação de tabelas e carregamento de dados.
    """

    def __init__(self, db_uri: str):
        self.db_uri = db_uri
        self.conn = None

    def connect(self):
        """
        Estabelece a conexão com o servidor Neon.
        """
        try:
            log_and_pause("Estabelecendo conexão com o banco de dados Neon PostgreSQL...")
            self.conn = psycopg2.connect(self.db_uri)
            self.conn.autocommit = True
            log_and_pause("Conexão estabelecida com sucesso!")
        except Exception as e:
            print(f"Erro ao conectar ao banco (função connect): {e}")

    def create_table(self):
        """
        Cria (ou Recria) a tabela 'titanic_clean' no banco de dados.
        """
        query = """
        DROP TABLE IF EXISTS titanic_clean;
        CREATE TABLE titanic_clean (
            sobreviveu INTEGER,
            classe INTEGER,
            sexo VARCHAR(20),
            idade INTEGER,
            irmaos_conjugue INTEGER,
            pais_filhos INTEGER,
            tarifa DECIMAL(10, 2),
            embarque VARCHAR(5),
            cabine VARCHAR(20),
            titulo VARCHAR(50),
            tamanho_familia INTEGER,
            sozinho INTEGER
        );
        """
        try:
            log_and_pause("Criando estrutura da tabela 'titanic_clean' no PostgreSQL...")
            with self.conn.cursor() as cur:
                cur.execute(query)
            log_and_pause("Tabela criada com sucesso.")
        except Exception as e:
            print(f"Erro ao criar tabela (função create_table): {e}")

    def insert_data(self, df: pd.DataFrame):
        """
        Insere os dados do DataFrame na tabela via extras.execute_values 
        (Melhor performance para inserir múltiplas linhas do Banco de Dados).
        """
        try:
            log_and_pause(f"Inserindo {len(df)} registros no banco de dados...")
            
            # Converter DataFrame para lista de tuplas
            tuplas = [tuple(x) for x in df.to_numpy()]
            cols = ','.join(list(df.columns))
            query = f"INSERT INTO titanic_clean ({cols}) VALUES %s"

            with self.conn.cursor() as cur:
                extras.execute_values(cur, query, tuplas)
            
            log_and_pause("Dados Inseridos com sucesso no Neon Serverless!")
        except Exception as e:
            print(f"Erro ao inserir dados (função insert_data): {e}")

    def execute_query_to_df(self, query: str) -> pd.DataFrame:
        """
        Executa uma consulta SQL e retorna o resultado como um DataFrame Pandas.
        """
        try:
            log_and_pause(f"Executando consulta SQL: {query[:500]}...")

            # Silenciar / ignorar o Warning do Pandas para psycopg2
            with warnings.catch_warnings():
                warnings.filterwarnings("ignore", category=UserWarning)
                df_result = pd.read_sql_query(query, self.conn)

            return df_result
        except Exception as e:
            print(f"Erro ao executar query (função execute_query_to_df): {e}")
            return pd.DataFrame()

    def close(self):
        """
        Fecha a conexão com o banco.
        """
        if self.conn:
            self.conn.close()
            log_and_pause("Conexão com o banco de dados encerrada.")