<br>

# 💻 Projeto de Conclusão do Curso "Introdução ao Data Science"

![Logos](./images/logos.png)

<br>
<br>

# 🚢 AED (Análise Exploratória de Dados): O Desastre do Titanic


> **Titanic Data Pipeline & Storytelling:** Este projeto implementa um pipeline de dados automatizado que transforma dados brutos do Titanic em insights estratégicos. Através de uma arquitetura modular, os dados são minerados com Pandas, persistidos em um banco PostgreSQL (Neon) e analisados via Queries SQL para a geração de visualizações gráficas profissionais.

<br>

## 🎯 Propósito

> O objetivo central é aplicar os conhecimentos aprendidos no curso e demonstrar a viabilidade de um fluxo de **Engenharia de Dados** moderno, focado em:

1. **Separação de Responsabilidades:** Módulos isolados para ETL, Persistência e Análise.
2. **Eficiência de Processamento:** Delegação da inteligência analítica ao motor SQL.
3. **Data Storytelling:** Uso de visualizações avançadas para explicar a logística da sobrevivência (proximidade física vs. status social).

<br>

## 📖 Documentação Completa

 Para uma análise profunda sobre a arquitetura do código e o storytelling detalhado dos dados, consulte o documento oficial:

> **[Download da Documentação Técnica (PDF)](./Documentacao_Completa_Projeto.pdf)** 

<br>

## 🚀 Como Começar (Instalação)

> ### Pré-requisitos

* **Python:** Versão 3.12.3 ou superior.
* **Banco de Dados:** Uma instância ativa no [Neon Serverless PostgreSQL](https://neon.com/).

<br>

> ### Instalação e Configuração

<br>

1. **Clone o repositório e acesse a pasta:**
```bash

git clone https://github.com/lf-vampre/sctec-intro-datascience
cd sctec-intro-datascience

```

<br>

2. **Crie e ative o ambiente virtual (venv):**
```bash

python3 -m venv venv # ou então: python -m venv venv

```

* Ativação (Linux/WSL/MacOS):
```bash

source venv/bin/activate

```

* Ativação (Windows - PowerShell):
```bash

.\venv\Scripts\Activate.ps1

```

<br>

3. **Instale as dependências:**
```bash

pip install -r requirements.txt

```

<br>

4. **Configure as Variáveis de Ambiente:**
Crie um arquivo `.env` na raiz do projeto e insira sua URI de conexão:
```env

DATABASE_URI=postgresql://usuario:senha@seu-endpoint.neon.tech/neondb?sslmode=require&channel_binding=require

```

<br>

## 💻 Uso Básico

> Para iniciar o pipeline completo (Carga -> Limpeza -> Carga no Banco -> Análise SQL -> Gráficos), execute o comando abaixo no terminal:

```bash

python3 main.py # ou então: python main.py

```

O sistema imprimirá logs em tempo real e aguardará sua interação em cada etapa crítica. Os gráficos gerados serão salvos automaticamente na pasta `/charts`.

<br>

## 📊 Visualizações e Resultados

> Abaixo estão exemplos dos insights gerados pelo pipeline, para análise mais detalhada e storytelling dos dados acesse a documentação completa:

<br>

| Gráfico | Screenshots |
| --- | --- |
| 01_sobrevivencia_sexo_classe | <img src="./charts/01_sobrevivencia_sexo_classe.png" alt="Logos" width="250" > |
| 02_analise_titulos | <img src="./charts/02_analise_titulos.png" alt="Logos" width="250" > |
| 03_analise_geografica | <img src="./charts/03_analise_geografica.png" alt="Logos" width="250" > |
| 04_idade_vs_tarifa_dispersao | <img src="./charts/04_idade_vs_tarifa_dispersao.png" alt="Logos" width="250" > |
| 05_impacto_familiar | <img src="./charts/05_impacto_familiar.png" alt="Logos" width="250" > |
| 06_faixas_etarias | <img src="./charts/06_faixas_etarias.png" alt="Logos" width="250" > |

<br>

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python (Pandas, Seaborn, Matplotlib, Psycopg2).
* **Banco de Dados:** PostgreSQL (Neon Cloud).
* **Ambiente:** VS Code / WSL.
* **Orquestração:** Lógica modular em Python.

---

<br>

## 📖 Indice da Documentação Completa (**[Baixar PDF](./Documentacao_Completa_Projeto.pdf)**)
<br>

    1. Introdução e Objetivo

    2. Conhecimentos Aplicados

	    2.1. Ambiente e Infraestrutura

        2.2. Arquitetura de Software

        2.3. Engenharia e Ciência de Dados

        2.4. Persistência e Linguagem SQL

        2.5. Visualização e Storytelling

        2.6. Versionamento e Segurança

    3. Tecnologias, Ambiente e Instalação

    4. Fluxo de Dados (Pipeline)

	    4.1. Extração e Transformação (DataHandler)

		4.2. Carga e Persistência (DatabaseHandler)

		4.3. Processamento Analítico (Analysis)

		4.4. Comunicação Visual (Visualizer)

		4.5. Orquestração (Main)

    5. Arquitetura e Organização do Código (Passo a passo)

    6. Metodologia, Tratamento e Persistência (Datahandler / DatabaseHandler)

	    6.1. Tratamento e Engenharia de Atributos (`DataHandler`)

		6.2. Persistência e Integração (`DatabaseHandler`)

    7. Processamento de Análises (Analysis)
	
        7.1. Ações Realizadas via SQL

    8. Visualização Técnica (Visualizer)

	    8.1. Arquitetura da Classe Visualizer

		8.2. Portfólio de Gráficos Gerados

    9. Insights e Storytelling 

	    9.1. A Pirâmide Social (Sobrevivência por Sexo e Classe)

		9.2. O Peso do Título: Hierarquia e Sobrevivência

		9.3. Geografia do Desastre: Volume vs. Chance de Sobrevivência

		9.4. O Preço da Vida: Dispersão entre Idade, Tarifa e Sobrevivência

		9.5. Dinâmica Familiar (O Custo da União)

		9.6. Vulnerabilidade Cruzada: Faixa Etária vs. Classe Social

    10. Conclusão


