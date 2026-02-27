import os
from dotenv import load_dotenv
from src import DataHandler, DatabaseHandler, Analysis, Visualizer, log_and_pause

# Carrega as variáveis do arquivo .env
load_dotenv()

def main():
    # 1. Configurações de Caminhos e Banco
    CSV_PATH = "data/titanic_dataset.csv"
    # Busca a URI de forma segura
    DATABASE_URI = os.getenv("DATABASE_URI")

    if not DATABASE_URI:
        print("Erro: DATABASE_URI não encontrada no arquivo .env")
        return

    log_and_pause(">>> INICIANDO PIPELINE PROJETO TITANIC / SCTEC <<<")

    # 2. Mineração e Preparação (Pandas)
    handler = DataHandler(CSV_PATH)
    handler.load_data()
    handler.clean_data()
    df_clean = handler.transform_data()

    # 3. Integração e Persistência (PostgreSQL)
    db = DatabaseHandler(DATABASE_URI)
    db.connect()
    db.create_table()
    db.insert_data(df_clean)

    # 4. Análise Exploratória (Queries SQL)
    # Aqui o SQL processa e o Python apenas recebe o resultado final
    obj_analise = Analysis(db)
    
    res_sexo_classe = obj_analise.get_sobreviventes_por_sexo_e_classe()
    res_titulos     = obj_analise.get_analise_de_titulos()
    res_familiar    = obj_analise.get_analise_familiar()
    res_geo_fin     = obj_analise.get_analise_geografica_e_financeira()
    res_faixas      = obj_analise.get_analise_faixas_etarias()

    # 5. Visualização e Storytelling (Matplotlib/Seaborn)
    # Transformamos as tabelas SQL em graficos
    obj_viz = Visualizer(output_dir="charts")
    
    obj_viz.plot_sobrevivencia_sexo_classe(res_sexo_classe)
    obj_viz.plot_analise_titulos(res_titulos)
    obj_viz.plot_analise_geografica(res_geo_fin)
    obj_viz.plot_dispersao_idade_tarifa(df_clean)
    obj_viz.plot_impacto_familiar(res_familiar)
    obj_viz.plot_faixas_etarias(res_faixas)

    # 6. Encerramento
    db.close()
    log_and_pause(">>> PIPELINE CONCLUÍDO COM SUCESSO! Verifique a pasta /charts <<<")

if __name__ == "__main__":
    main()