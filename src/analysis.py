import pandas as pd
from src.utils import log_and_pause

class Analysis:
    """
    Interface de Análise Exploratória. 
    Transforma dados brutos em insights estratégicos via consulta SQL,
    retornando os dados da consulta.
    """

    def __init__(self, db_handler):
        self.db_handler = db_handler

    def get_sobreviventes_por_sexo_e_classe(self):
        """
        1. Sobrevivência por Sexo e Classe (Socioeconômico).
        """
        query = """
        SELECT sexo, classe, 
               COUNT(*) as total,
               ROUND(AVG(sobreviveu) * 100, 2) as taxa_sobrevivencia
        FROM titanic_clean
        GROUP BY sexo, classe ORDER BY classe, sexo;
        """
        print("\n[LOG] Analisando o impacto cruzado: Gênero vs. Classe Social...")
        return self.db_handler.execute_query_to_df(query)

    def get_analise_de_titulos(self):
        """
        2. Analisa a sobrevivência de todos os títulos (Mr, Mrs, Miss, Master, Rare).
        Isso permite ver o contraste entre o sacrifício masculino (Mr), 
        a prioridade feminina (Miss/Mrs) e o destino da elite (Rare).
        """
        query = """
        SELECT 
            titulo, 
            classe,
            COUNT(*) as total,
            SUM(sobreviveu) as sobreviventes,
            ROUND(AVG(sobreviveu) * 100, 2) as taxa_sobrevivencia
        FROM titanic_clean
        GROUP BY titulo, classe
        ORDER BY taxa_sobrevivencia DESC;
        """
        print("\n[LOG] Analisando a hierarquia social completa: Títulos vs. Classe...")
        return self.db_handler.execute_query_to_df(query)

    def get_analise_familiar(self):
        """
        3. Impacto do tamanho da família e de viajar sozinho.
        """
        query = """
        SELECT sozinho, tamanho_familia,
               COUNT(*) as total,
               ROUND(AVG(sobreviveu) * 100, 2) as taxa_sobrevivencia
        FROM titanic_clean
        GROUP BY sozinho, tamanho_familia ORDER BY tamanho_familia;
        """
        print("\n[LOG] Analisando Dinâmica Familiar: Famílias grandes tiveram mais dificuldade?")
        return self.db_handler.execute_query_to_df(query)

    def get_analise_geografica_e_financeira(self):
        """
        4. Análise Geografica e Financeira. Porto de Embarque vs. Tarifa e Sobrevivência.
        """
        query = """
        SELECT embarque, 
               COUNT(*) as total_passageiros, -- Adicionamos a contagem real aqui
               ROUND(AVG(tarifa), 2) as tarifa_media,
               ROUND(AVG(sobreviveu) * 100, 2) as taxa_sobrevivencia
        FROM titanic_clean
        GROUP BY embarque ORDER BY total_passageiros DESC;
        """
        print("\n[LOG] Analisando geografia e valor da tarifa: O porto de embarque e a tarifa influenciaram a sobrevivência?")
        return self.db_handler.execute_query_to_df(query)

    def get_analise_faixas_etarias(self):
        """
        5. Faixas Etárias: A prioridade foi real para crianças em todas as classes?
        """
        query = """
        SELECT 
            CASE 
                WHEN idade <= 12 THEN '(0-12) Criança'
                WHEN idade <= 18 THEN '(13-18) Adolescente'
                WHEN idade <= 59 THEN '(19-59) Adulto'
                ELSE '(60+) Idoso'
            END as faixa_etaria,
            classe,
            COUNT(*) as total,
            ROUND(AVG(sobreviveu) * 100, 2) as taxa_sobrevivencia
        FROM titanic_clean
        GROUP BY faixa_etaria, classe ORDER BY faixa_etaria, classe;
        """
        print("\n[LOG] Categorizando idades: Verificando a regra 'Mulheres e Crianças primeiro'...")
        return self.db_handler.execute_query_to_df(query)