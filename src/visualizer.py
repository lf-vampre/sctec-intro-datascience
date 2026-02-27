import matplotlib.pyplot as plt
import seaborn as sns
import os
from src.utils import log_and_pause

class Visualizer:
    """
    Classe responsável pela geração de visualizações gráficas e 
    storytelling dos dados do Titanic.
    """

    def __init__(self, output_dir: str = "charts"):
        self.output_dir = output_dir
        # Cria a pasta 'charts' caso não exista
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
        
        # Configuração global de estilo
        sns.set_theme(style="whitegrid", palette="muted")

    def _save_chart(self, filename: str):
        """
        Método interno para salvar o gráfico e limpar a memória.
        """
        path = os.path.join(self.output_dir, filename)
        plt.savefig(path, bbox_inches='tight')
        plt.close()
        log_and_pause(f"Gráfico salvo com sucesso: {path}")

    def plot_sobrevivencia_sexo_classe(self, df):
        """
        Gera gráfico de barras para Sobrevivência por Sexo e Classe.
        """
        print(f"\n[LOG] Gerando gráfico: Sobrevivência por Gênero e Classe...")
        plt.figure(figsize=(10, 6))
        sns.barplot(data=df, x="classe", y="taxa_sobrevivencia", hue="sexo")
        plt.title("Taxa de Sobrevivência: O Abismo entre Gênero e Classe Social")
        plt.ylabel("Taxa de Sobrevivência (%)")
        plt.xlabel("Classe Social (1ª, 2ª e 3ª)")
        self._save_chart("01_sobrevivencia_sexo_classe.png")

    def plot_analise_titulos(self, df):
        """
        Gera gráfico de barras horizontais para análise de Títulos.
        """
        print(f"\n[LOG] Gerando gráfico: Análise de Títulos Sociais...")
        plt.figure(figsize=(10, 8))
        # Ordenando por taxa de sobrevivência para melhor visualização
        df_sorted = df.sort_values("taxa_sobrevivencia", ascending = False)
        sns.barplot(data=df_sorted, x="taxa_sobrevivencia", y="titulo", palette="viridis", hue="titulo", legend=False)
        plt.title("Sobrevivência por Título: Master e Ladies primeiro?")
        plt.xlabel("Taxa de Sobrevivência (%)")
        self._save_chart("02_analise_titulos.png")

    def plot_analise_geografica(self, df):
        """
        Gera gráfico combinado: Volume de passageiros e Taxa de Sobrevivência.
        """
        print(f"\n[LOG] Gerando gráfico: Volume vs Sobrevivência por Porto...")

        fig, ax1 = plt.subplots(figsize=(10, 6))

        # Eixo 1: Barras para volume de passageiros
        sns.barplot(data=df, x="embarque", y="total_passageiros", alpha=0.5, ax=ax1, hue="embarque", palette="Blues_d", legend=False)
        ax1.set_ylabel("Total de Passageiros")
        ax1.set_xlabel("Porto de Embarque (C = Cherbourg, Q = Queenstown, S = Southampton)")

        # Eixo 2: Linha para taxa de sobrevivência
        ax2 = ax1.twinx()
        sns.lineplot(data=df, x="embarque", y="taxa_sobrevivencia", marker="o", color="red", ax=ax2, linewidth=3)
        ax2.set_ylabel("Taxa de Sobrevivência (%)")
        # Mantém a escala de 0 a 100%
        ax2.set_ylim(0, 100) 

        plt.title("Geografia do Desastre: Volume de Embarque vs. Chance de Sobrevivência")
        self._save_chart("03_analise_geografica.png")

    def plot_dispersao_idade_tarifa(self, df):
        """
        Gera um JointPlot - 2 gráficos em um
        (Dispersão + Histogramas laterais)
        """
        print(f"\n[LOG] Gerando JointPlot (Dispersão e Histogramas): Relação Idade, Tarifa e sobrevivência...")
        
        # JointGrid base
        g = sns.JointGrid(data=df, x="idade", y="tarifa", hue="sobreviveu", palette={0: "orange", 1: "green"}, height=10)
        g.figure.set_size_inches(16, 8)

        # Plotar a camada de fundo: quem não sobreviveu
        sns.scatterplot(
            data=df[df['sobreviveu'] == 0], 
            x="idade", y="tarifa", 
            marker="X", color="red", alpha=0.5, s=30, 
            ax=g.ax_joint, label="Não Sobreviveu", legend=False
        )

        # Plotar a camada da frente: quem sobreviveu
        sns.scatterplot(
            data=df[df['sobreviveu'] == 1], 
            x="idade", y="tarifa", 
            marker="o", color="green", alpha=0.5, s=30,
            ax=g.ax_joint, label="Sobreviveu", legend=False
        )

        # Histogramas nas bordas
        g.plot_marginals(sns.kdeplot, fill=True, common_norm=False, alpha=0.3)

        g.figure.suptitle("O Preço da Vida: Dispersão entre Idade, Tarifa e Sobrevivência", y=1.02, fontsize=16)
        g.ax_joint.set_xlabel("Idade")
        g.ax_joint.set_ylabel("Tarifa")
        
        # Ajuste de legendas
        handles, labels = g.ax_joint.get_legend_handles_labels()
        g.ax_joint.legend(handles=handles[0:2], labels=["Não Sobreviveu", "Sobreviveu"], loc='upper right', title="Status")

        # Salvar o gráfico (diferente da função _save_chart)
        path = os.path.join(self.output_dir, "04_idade_vs_tarifa_dispersao.png")
        g.figure.savefig(path, bbox_inches='tight')
        plt.close()
        log_and_pause(f"Gráfico JointGrid otimizado salvo em: {path}")              

    def plot_impacto_familiar(self, df):
        """
        Gera gráfico de barras sobre dinâmica familiar.
        """
        print(f"\n[LOG] Gerando gráfico: Impacto do Tamanho da Família...")
        plt.figure(figsize=(10, 6))
        sns.lineplot(data=df, x="tamanho_familia", y="taxa_sobrevivencia", marker="o", linewidth=2.5)
        plt.title("Dinâmica Familiar: Tamanho da Família vs. Chance de Sobrevivência")
        plt.xlabel("Número de Membros da Família")
        plt.ylabel("Taxa de Sobrevivência (%)")
        self._save_chart("05_impacto_familiar.png")

    def plot_faixas_etarias(self, df):
        """
        Gera gráfico de barras para faixas etárias e classes.
        """
        print(f"\n[LOG] Gerando gráfico: Sobrevivência por Faixa Etária...")
        plt.figure(figsize=(12, 6))
        sns.barplot(data=df, x="faixa_etaria", y="taxa_sobrevivencia", hue="classe")
        plt.title("Prioridade Etária: A regra 'Crianças Primeiro' funcionou em todas as classes?")
        plt.xlabel("Faixa Etária")
        plt.ylabel("Taxa de Sobrevivência (%)")
        self._save_chart("06_faixas_etarias.png")  