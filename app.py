import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/events.csv", index_col=False)
#print(df.columns)

#print(df["bodypart"].unique())


#Realizei a filtragem do dataset para isolar apenas os eventos de interesse
gols = df[df["is_goal"] == 1]



#print(gols.head())
#print(f"Total de Gols encontrados: {gols.shape[0]}")

# Conta quantos partes do corpo fizeram gols, nesse caso só haviam 3 partes
contagem_pes = gols["bodypart"].value_counts()

#print(contagem_pes)

#print(gols["bodypart"].value_counts())

pe_direito = contagem_pes[1.0]
pe_esquerdo = contagem_pes[2.0]
gols_cabeca = contagem_pes[3.0]
print(f"Foram feitos {pe_direito} gols de pé direito, {pe_esquerdo} de pé esquerdo e {gols_cabeca} gols de cabeça")


# Aqui era a questão principal, qual era a diferença de uma para outra perna
diferenca = pe_direito - pe_esquerdo
print(diferenca)


# representação gráfica!
contagem_pes.plot(kind="bar")

plt.title("Diferença entre gols de cabeça, pés direito e esquerdo")

plt.ylabel("Quantidade de gols")
 
plt.xlabel("Pé direito, esquerdo ou cabeça")

plt.savefig("grafico_gols.png")

plt.show()



