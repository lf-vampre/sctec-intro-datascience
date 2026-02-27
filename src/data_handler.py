import pandas as pd
from src.utils import log_and_pause

class DataHandler:
    """
    Classe para tratamento dos Dados do Dataset Titanic.
    Realiza limpeza, extrai títulos dos nomes para tratar os nulos da coluna idade,
    verifica duplicados, trata coluna cabines e embarque,
    traduz colunas e calcula tamanho de famílias com base nas colunas SibSp / Parch.
    """

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.df = None

    def load_data(self):
        """
        Carrega o CSV e exibe o estado inicial dos dados.
        """
        try:
            log_and_pause("Iniciando a carga do arquivo Titanic CSV...")
            self.df = pd.read_csv(self.file_path)
            print("-------------------------")
            print("Dados encontrados...")
            print(self.df.head())
            log_and_pause(f"Carga completa. Registros: {self.df.shape[0]} | Colunas: {self.df.shape[1]}")
        except Exception as e:
            print(f"Erro ao carregar CSV (função load_data): {e}")

    def _extract_titles(self):
        """
        Método interno para extrair títulos (Exemplo: Mr, Mrs, Master) dos nomes.
        """
        log_and_pause("Extraindo títulos (ex: Mr., Master.) da coluna 'Name'...")
        # Regex para capturar a palavra que termina com ponto (Inserido 'r' para transformar em 'Raw String' e ignorar o escape \)
        self.df['Title'] = self.df['Name'].str.extract(r' ([A-Za-z]+)\.', expand=False)
        
        # Agrupando títulos raros ou equivalentes
        self.df['Title'] = self.df['Title'].replace(['Lady', 'Countess','Capt', 'Col','Don', 
                                                     'Dr', 'Major', 'Rev', 'Sir', 'Jonkheer', 'Dona'], 'Rare')
        self.df['Title'] = self.df['Title'].replace('Mlle', 'Miss')
        self.df['Title'] = self.df['Title'].replace('Ms', 'Miss')
        self.df['Title'] = self.df['Title'].replace('Mme', 'Mrs')
        
        log_and_pause(f"Títulos extraídos. Distribuição:\n{self.df['Title'].value_counts()}")

    def clean_data(self):
        """
        Realiza limpeza nos dados e preenchimento de nulos.
        """
        try:
            # 1. Extração de Títulos (Necessário para imputar idade com precisão)
            self._extract_titles()

            # 2. Tratamento de Idade (Mediana por Título)
            log_and_pause("Tratando nulos em 'Age' usando a mediana de cada Título...")
            # Preenche com a mediana da idade em cada título e assegura que mesmo que não encontre um título preencha com a mediana global.
            self.df['Age'] = self.df['Age'].fillna(self.df.groupby('Title')['Age'].transform('median')).fillna(self.df['Age'].median())
            log_and_pause("Nulos em 'Age' preenchidos com sucesso.")

            # 3. Tratamento de Cabine e Embarque
            log_and_pause("Tratando nulos em 'Cabin' (U) e 'Embarked' (Moda)...")
            self.df['Cabin'] = self.df['Cabin'].fillna('U')
            # Preenche com o valor mais encontrado na base de dados, selecionando o primeiro [0]
            self.df['Embarked'] = self.df['Embarked'].fillna(self.df['Embarked'].mode()[0])
            
            # 4. Duplicatas
            duplicados = self.df.duplicated().sum()
            self.df.drop_duplicates(inplace=True)
            log_and_pause(f"Limpeza concluída. {duplicados} duplicatas removidas.")

        except Exception as e:
            print(f"Erro na limpeza (função clean_data): {e}")

    def transform_data(self):
        """
        Cálculo do tamanho da família (dois novos campos 'FalilySize e IsAlone') e tradução de colunas.
        """
        try:
            log_and_pause("Iniciando Criação de novos recursos (Tamanho de Família)...")
            
            # Cálculo do tamanho da família (Irmãos + Pais + o próprio passageiro)
            self.df['FamilySize'] = self.df['SibSp'] + self.df['Parch'] + 1
            
            # Criando flag 'IsAlone' (1 se estiver sozinho, 0 se acompanhado)
            self.df['IsAlone'] = 0
            self.df.loc[self.df['FamilySize'] == 1, 'IsAlone'] = 1
            
            log_and_pause("Removendo colunas irrelevantes e renomeando...")
            
            # Descarte de colunas após extração de inteligência
            cols_to_drop = ['PassengerId', 'Name', 'Ticket']
            self.df.drop(columns=cols_to_drop, inplace=True)
            
            # Mapeamento para Português
            map_cols = {
                'Survived': 'sobreviveu', 'Pclass': 'classe', 'Sex': 'sexo',
                'Age': 'idade', 'SibSp': 'irmaos_conjugue', 'Parch': 'pais_filhos',
                'Fare': 'tarifa', 'Embarked': 'embarque', 'Cabin': 'cabine',
                'Title': 'titulo', 'FamilySize': 'tamanho_familia', 'IsAlone': 'sozinho'
            }
            self.df.rename(columns=map_cols, inplace=True)
            
            # Tipagem final (para posterior adição ao postgres)
            self.df['idade'] = self.df['idade'].astype(int)
            self.df['tarifa'] = self.df['tarifa'].round(2)

            print("-------------------------")
            print("Dados finais...")
            print(self.df.head())
            log_and_pause("Dataframe finalizado e pronto para Análise Exploratória / Manipulação do Postgres.")
            return self.df
            
        except Exception as e:
            print(f"Erro na transformação (função transform_data): {e}")