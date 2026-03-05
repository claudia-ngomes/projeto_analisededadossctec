import pandas as pd
import matplotlib.pyplot as plt

# Importando os dados
df = pd.read_csv("titanic_dataset.csv")

# Mostrando as primeiras linhas
print("Primeiras linhas do dataset:")
print(df.head())

print("Informações gerais:")
print(df.info())

print("Estatísticas descritivas:")
print(df.describe())
#| Percebi que em informações gerais mostra a quantidade colunas e linhas e quais colunas tem valores nulos, portanto a coluna de idade tem 177 nulos, a de cabine maior parte com 687 nulos e a de embarque com apenas 2 nulos.

# Remover coluna com muitos valores nulos
df.drop(columns=["Cabin"], inplace=True)

# Preencher valores nulos da idade com a média
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Remover registros com Embarked nulo
df.dropna(subset=["Embarked"], inplace=True)

# Conferência final
print("Valores nulos após tratamento:")
print(df.isnull().sum())

#Análise
#Taxa geral de sobrevivência
print("Taxa geral de sobrevivência:")
print(df["Survived"].mean())

# a taxa geral de passageiros sobreviventes foi de 38%, a minoria do total, e o qual sexo sobreviveu mais?

print("Taxa de sobrevivência por sexo:")
print(df.groupby("Sex")["Survived"].mean())

# oberserva-se que o sexo feminino foi maior numero de sobreviventes dentro da taxa geral.

#Agora quero ver se a classe social influenciou
print("Taxa de sobrevivência por classe:")
print(df.groupby("Pclass")["Survived"].mean())

#Passagerios da primeira classe tiveram maiores chances de sobreviver.

#Quero vizualizar então a taxa de sobrevivencia das classe e genero de cada uma delas.
print("Taxa de sobrevivência por classe e sexo:")
print(df.groupby(["Pclass", "Sex"])["Survived"].mean())

df.groupby(["Pclass", "Sex"])["Survived"].mean().unstack().plot(kind="bar")

plt.title("Sobrevivência por Classe e Sexo")
plt.ylabel("Taxa de Sobrevivência")
plt.xlabel("Classe")
plt.show()

#O sexo foi um fator determinante, por que indiferente das classse o sexo feminino foi maior numero de sobreviventes.