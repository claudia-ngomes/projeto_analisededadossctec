Análise Exploratória – Dataset Titanic
1. Objetivo

O objetivo deste projeto foi realizar uma Análise Exploratória de Dados (AED) utilizando a base pública do Titanic, com a finalidade de entender melhor os dados e identificar quais fatores podem ter influenciado na sobrevivência dos passageiros. A análise foi desenvolvida em Python, utilizando principalmente as bibliotecas pandas e matplotlib.

2. Compreensão inicial dos dados

Após importar o arquivo CSV, foram analisadas as primeiras linhas do dataset, além das informações gerais, como quantidade de registros, tipos de dados e presença de valores nulos.

O conjunto de dados possui 891 passageiros e 12 colunas, incluindo informações como classe, sexo, idade, valor da passagem e situação de sobrevivência.

Durante essa etapa, foi possível identificar que algumas colunas apresentavam valores ausentes, especialmente Age, Cabin e Embarked.

3. Tratamento dos dados

Foram encontradas inconsistências nas seguintes colunas:

Age com 177 valores nulos

Cabin com 687 valores nulos

Embarked com 2 valores nulos

Para resolver esses problemas:

A coluna Cabin foi removida, pois a maioria dos valores estava ausente.

A coluna Age teve seus valores nulos preenchidos com a média das idades.

As duas linhas com valores nulos em Embarked foram removidas, pois representavam uma parcela muito pequena do total.

Após o tratamento, o dataset ficou sem valores nulos, permitindo uma análise mais consistente.

4. Principais análises realizadas
Taxa geral de sobrevivência

Foi identificado que aproximadamente 38% dos passageiros sobreviveram ao naufrágio, indicando que a maioria não resistiu ao desastre.

Sobrevivência por sexo

A análise mostrou uma diferença bastante significativa entre homens e mulheres:

Cerca de 74% das mulheres sobreviveram.

Apenas cerca de 19% dos homens sobreviveram.

Isso demonstra que o sexo foi um dos fatores mais importantes para a sobrevivência.

Sobrevivência por classe

Também foi observada influência da classe social:

1ª classe: aproximadamente 63% sobreviveram.

2ª classe: cerca de 47% sobreviveram.

3ª classe: cerca de 24% sobreviveram.

Passageiros da 1ª classe tiveram maior chance de sobrevivência.

Análise conjunta de classe e sexo

Ao cruzar as variáveis classe e sexo, foi possível perceber que mulheres tiveram altas taxas de sobrevivência em praticamente todas as classes, principalmente na 1ª e 2ª.

Inclusive, mulheres da 3ª classe tiveram maior taxa de sobrevivência do que homens da 1ª classe, mostrando que o fator sexo foi ainda mais determinante que a classe.

5. Conclusão

A análise exploratória permitiu identificar padrões importantes no conjunto de dados. O sexo e a classe do passageiro foram os fatores que mais influenciaram a sobrevivência.

O projeto demonstrou como, mesmo com técnicas básicas de análise de dados, é possível extrair informações relevantes e gerar insights a partir de um conjunto de dados real.