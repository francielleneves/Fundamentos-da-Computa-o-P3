# ⚡ Monitor de Consumo de Energia

Programa em Python que calcula quanto cada aparelho elétrico consome por mês, quanto ele custa na conta de luz e mostra um ranking do maior para o menor consumo.

**Integrantes:**
- Franciele Rodrigues Neves - 	20260009720
- João Guilherme Dias de Andrade - 20260009480
- Davi Serejo Lopes de Souza - 20260009829
- Arthur Felipe Oliveira Silva - 20260009981
- Cayo Felipe Moura luz Ferreira - 2026000992
- Caio Denis Silva Sena - 20260009936

**Disciplina:** Fundamentos da Computação – Avaliação P3
**Curso:** Bacharelado Interdisciplinar em Ciência e Tecnologia (BICT)
**Instituição:** Universidade Federal do Maranhão (UFMA)

---

## 1. Descrição do problema (Etapa 1)

Muitas pessoas recebem a conta de luz sem saber **quais aparelhos mais pesam no valor final**. Sem essa informação, fica difícil decidir onde economizar.

**Quem se beneficia:**
- moradores que querem reduzir a conta de luz;
- estudantes que dividem contas em repúblicas e kitnets e precisam saber quanto cada aparelho custa;
- pessoas interessadas em consumo consciente de energia.

---

## 2. Fundamentos computacionais utilizados

| Fundamento | Como aparece no projeto |
|---|---|
| **Decomposição** | O problema foi dividido em 5 partes: cadastro, cálculo de consumo, cálculo de custo, ordenação e relatório. |
| **Reconhecimento de padrões** | Todo aparelho é tratado da mesma forma: as mesmas fórmulas servem para geladeira, chuveiro, TV etc. |
| **Abstração** | Ignoramos standby, variação de tensão, bandeiras tarifárias, impostos e eficiência real dos aparelhos. Cada aparelho é representado só por nome, potência, horas/dia e dias/mês. |
| **Algoritmo** | Sequência de passos bem definida: ler dados → calcular → ordenar → mostrar relatório. |
| **Variáveis** | Guardam a tarifa, os dados de cada aparelho e os totais. |
| **Condicionais** (`if/elif/else`) | Validam as entradas (sem zero, negativos ou texto) e decidem quando usar a tarifa padrão. |
| **Laços** (`while`, `for`) | `while` repete o cadastro até o usuário digitar "fim"; `for` percorre o ranking e acumula os totais. |
| **Funções** (`def`, `return`) | `ler_numero`, `ler_tarifa`, `calcular`, `pegar_consumo` e `formatar` separam as tarefas e evitam repetição. |
| **Listas** | `aparelhos` guarda todos os aparelhos cadastrados. |
| **Dicionários** | Cada aparelho é um dicionário com as chaves `nome`, `potencia`, `horas`, `dias`, `consumo` e `custo`. |

---

## 3. Solução proposta

### 3.1 Estratégia (Etapa 2)

- **Fórmulas:**
  - `consumo (kWh) = potência (W) × horas por dia × dias ÷ 1000`
  - `custo (R$) = consumo (kWh) × tarifa (R$/kWh)`
- **Linguagem:** Python, executado no terminal.
- Cada aparelho é um **dicionário** guardado dentro de uma **lista**.
- Uma **função** calcula consumo e custo; um **laço** acumula os totais.
- A lista é **ordenada** do maior para o menor consumo.
- **Condicionais** validam as entradas (sem valores negativos ou zero).
- **Tarifa:** o usuário digita o valor; se apertar Enter sem digitar nada, o programa usa a constante `TARIFA_PADRAO = 0.85` (R$/kWh), definida no início do código.
- Os números podem ser digitados com **vírgula ou ponto** (ex.: `0,85` ou `0.85`).

### 3.2 Pseudocódigo (Etapa 3)

```
algoritmo "MonitorConsumoEnergia"

const
   TARIFA_PADRAO <- 0.85

var
   aparelhos, ranking : lista
   nome, textoTarifa : caractere
   potencia, horas, dias, tarifa : real
   consumo, custo, consumoTotal, custoTotal, porcentagem : real
   posicao : inteiro

funcao calcular(potencia, horas, dias, tarifa)
   consumo <- potencia * horas * dias / 1000
   custo <- consumo * tarifa
   retorne consumo, custo
fimfuncao

inicio
   escreva("Tarifa em R$/kWh (Enter = padrão): ")
   leia(textoTarifa)
   se textoTarifa = "" entao
      tarifa <- TARIFA_PADRAO
   senao
      tarifa <- numero(textoTarifa)   // repete a leitura se for inválido ou <= 0
   fimse

   aparelhos <- lista vazia
   repita
      escreva("Nome do aparelho (ou 'fim'): ")
      leia(nome)
      se nome <> "fim" entao
         leia potencia, horas, dias   // cada um repete até ser > 0
         consumo, custo <- calcular(potencia, horas, dias, tarifa)
         adicione {nome, potencia, horas, dias, consumo, custo} em aparelhos
      fimse
   ate nome = "fim"

   se aparelhos estiver vazia entao
      escreva("Nenhum aparelho cadastrado.")
   senao
      ranking <- ordenar aparelhos por consumo, do maior para o menor
      consumoTotal <- 0
      custoTotal <- 0
      posicao <- 1
      para cada aparelho em ranking faca
         escreva(posicao, "º", aparelho.nome, aparelho.consumo, aparelho.custo)
         consumoTotal <- consumoTotal + aparelho.consumo
         custoTotal <- custoTotal + aparelho.custo
         posicao <- posicao + 1
      fimpara
      escreva("Consumo total:", consumoTotal, "kWh")
      escreva("Custo total: R$", custoTotal)
      porcentagem <- ranking[1].custo / custoTotal * 100
      escreva("Maior vilão:", ranking[1].nome, porcentagem, "%")
   fimse
fimalgoritmo
```

### 3.3 Fluxograma (Etapa 3)

```mermaid
flowchart TD
    A(["Início"]) --> B[/"Ler tarifa"/]
    B --> C{"Tarifa vazia?"}
    C -- Sim --> D["tarifa = TARIFA_PADRAO"]
    C -- Não --> E{"Número maior que zero?"}
    E -- Não --> B
    E -- Sim --> F["tarifa = valor digitado"]
    D --> G[/"Ler nome do aparelho"/]
    F --> G
    G --> H{"Nome = fim?"}
    H -- Não --> I[/"Ler potência, horas/dia e dias/mês"/]
    I --> J{"Valores válidos e maiores que zero?"}
    J -- Não --> I
    J -- Sim --> K["Calcular consumo e custo"]
    K --> L["Adicionar dicionário na lista"]
    L --> G
    H -- Sim --> M{"Lista vazia?"}
    M -- Sim --> N[/"Mostrar: nenhum aparelho cadastrado"/]
    M -- Não --> O["Ordenar do maior para o menor consumo"]
    O --> P["Percorrer o ranking acumulando os totais"]
    P --> Q[/"Mostrar ranking, consumo total, custo total e maior vilão"/]
    N --> R(["Fim"])
    Q --> R
```

### 3.4 Entradas, processamento e saídas (Etapa 3)

| Entradas | Processamento | Saídas |
|---|---|---|
| Tarifa em R$/kWh (ou Enter para usar o padrão) | Validação: rejeita texto, zero e negativos; troca vírgula por ponto | Mensagens de erro quando a entrada é inválida |
| Nome do aparelho (ou "fim") | `consumo = potência × horas × dias ÷ 1000` | Ranking com posição, nome, consumo (kWh) e custo (R$) |
| Potência (W) | `custo = consumo × tarifa` | Consumo total do mês (kWh) |
| Horas de uso por dia | Ordenação do maior para o menor consumo | Custo total do mês (R$) |
| Dias de uso no mês | Soma dos consumos e dos custos; cálculo da porcentagem | Aparelho que representa a maior porcentagem do custo |

### 3.5 Dados utilizados (Etapa 3)

| Variável | Tipo | Exemplo | Descrição |
|---|---|---|---|
| `TARIFA_PADRAO` | `float` (constante) | `0.85` | Tarifa usada quando o usuário aperta Enter |
| `tarifa` | `float` | `0.85` | Valor do kWh em reais |
| `aparelhos` | `list` | `[{...}, {...}]` | Lista com todos os aparelhos cadastrados |
| `aparelho` | `dict` | `{"nome": "TV", "potencia": 100.0, ...}` | Dados de um aparelho |
| `nome` | `str` | `"Geladeira"` | Nome do aparelho |
| `potencia` | `float` | `150.0` | Potência em watts (W) |
| `horas` | `float` | `24.0` | Horas de uso por dia (até 24) |
| `dias` | `float` | `30.0` | Dias de uso no mês (até 31) |
| `consumo` | `float` | `108.0` | Consumo mensal em kWh |
| `custo` | `float` | `91.8` | Custo mensal em R$ |
| `ranking` | `list` | `[{...}, {...}]` | Lista de aparelhos ordenada por consumo |
| `consumo_total` | `float` | `213.0` | Soma do consumo de todos os aparelhos |
| `custo_total` | `float` | `181.05` | Soma do custo de todos os aparelhos |
| `posicao` | `int` | `1` | Posição do aparelho no ranking |
| `porcentagem` | `float` | `50.70` | Quanto o maior vilão representa do custo total |

---

## 4. Como executar

1. Tenha o **Python 3** instalado (`python --version` para conferir).
2. Baixe ou clone este repositório.
3. No terminal, dentro da pasta do projeto, rode:

```bash
python monitor_energia.py
```

> No Linux/macOS pode ser necessário usar `python3 monitor_energia.py`.

---

## 5. Exemplo de uso

```
=== MONITOR DE CONSUMO DE ENERGIA ===
Tarifa em R$/kWh (Enter = 0,85):

Nome do aparelho (ou 'fim' para encerrar): Geladeira
Potência (W): 150
Horas de uso por dia: 24
Dias de uso no mês: 30

Nome do aparelho (ou 'fim' para encerrar): Chuveiro elétrico
Potência (W): 6000
Horas de uso por dia: 0,5
Dias de uso no mês: 30

Nome do aparelho (ou 'fim' para encerrar): TV
Potência (W): abc
  Valor inválido. Digite um número (ex.: 0,85).
Potência (W): 100
Horas de uso por dia: 5
Dias de uso no mês: 30

Nome do aparelho (ou 'fim' para encerrar): fim

===== RELATÓRIO MENSAL =====
Tarifa usada: R$ 0,85 por kWh

1º Geladeira - 108,00 kWh - R$ 91,80
2º Chuveiro elétrico - 90,00 kWh - R$ 76,50
3º TV - 15,00 kWh - R$ 12,75

Consumo total: 213,00 kWh
Custo total: R$ 181,05
Maior vilão: Geladeira - 50,70% do custo total
```

**Conferência das contas:**

| Aparelho | Consumo (W × h × dias ÷ 1000) | Custo (kWh × 0,85) |
|---|---|---|
| Geladeira | 150 × 24 × 30 ÷ 1000 = **108 kWh** | 108 × 0,85 = **R$ 91,80** |
| Chuveiro elétrico | 6000 × 0,5 × 30 ÷ 1000 = **90 kWh** | 90 × 0,85 = **R$ 76,50** |
| TV | 100 × 5 × 30 ÷ 1000 = **15 kWh** | 15 × 0,85 = **R$ 12,75** |
| **Total** | **213 kWh** | **R$ 181,05** |

Porcentagem da geladeira: 91,80 ÷ 181,05 × 100 ≈ **50,70%**.

> Observação: na vida real a geladeira não funciona na potência máxima 24 horas por dia (o motor liga e desliga). Pela nossa abstração, usamos a potência nominal o tempo todo, então o valor calculado é uma estimativa "para cima".

---

## 6. Etapa 5 – Reflexão crítica

**Perguntas-guia:**
1. Qual parte do projeto (decomposição, algoritmo, código, documentação) foi mais difícil para você e como você lidou com isso?
2. Que conceito da disciplina ficou mais claro depois de aplicá-lo em um problema real?
3. Se o projeto continuasse, o que você mudaria ou acrescentaria (por exemplo, bandeiras tarifárias ou divisão da conta entre moradores)?

### Davi Serejo Lopes de Souza
Ao longo da disciplina, aprendi que desenvolver um código vai muito além de simplesmente sentar em frente a uma tela e escrever linhas de programação. Existe todo um processo que envolve análise, raciocínio, paciência e, principalmente, a capacidade de decompor problemas e buscar soluções para diferentes situações.

Também gostaria de deixar meus agradecimentos ao professor, que sempre demonstrou muito empenho e dedicação ao longo das aulas. Sua presença, seus ensinamentos e a dinâmica utilizada para transmitir o conhecimento demonstraram não apenas sua capacidade de ensinar, mas também seu compromisso em compartilhar aquilo que aprendeu e continua aprendendo.

A disciplina me proporcionou uma nova perspectiva sobre a programação, mostrando que construir um código exige planejamento, persistência e disposição para enfrentar desafios. Levo comigo não apenas os conhecimentos técnicos adquiridos, mas também aprendizados que certamente serão importantes para minha formação acadêmica e profissional.

Meu agradecimento ao professor por todo o conhecimento compartilhado e pela dedicação demonstrada durante essa jornada.

palavras minhas professor

nao foi IA

“para mais mensagens como esse so pedir” kk 

### João Guilherme Dias de Andrade 
 De toda estrutura do projeto que criamos, o algoritmo pra foi a parte que exigiu mais trabalho da equipe. Pois deveríamo pensar na parte lógica após a decomposição da problemática e como levaríamos uma solução adequada para a situação e com a fidedignidade dos cálculos e informações.

De todas as etapas do projeto, a parte que mais me ensinou ao colocá-la em prática foi a decomposição da proposta em questão , deveríamos pegar toda informação da problemática , destrinchar e focar  naquilo que seria útil para o desenvolvimento do nosso projeto, atuando como um filtro e dessa forma sendo de suma importância para todo o processo.

No meu ponto de vista , o que poderia ser acrescentando seria um retorno ao usuário de qual eletrodoméstico especificamente ele poderia reduzir e de que forma o indivíduo poderia economizar ou dividir os gastos com outras pessoas que dividem a mesma moradia, tendo acesso também a renda da casa .

Desde já quero agradecer ao professor Rondinelli por apresentar a disciplina com uma dinâmica , determinação e amor pelo conteúdo de forma impecável, foi e continuará sendo um prazer aprender e absorver conhecimento de uma pessoa tão cheia do mesmo. Aprendi que mais do que programar , é pensar além, decompor problemas, filtrá-los , e estruturar uma solução para a sociedade ter mais acessibilidade ao mundo que a rodeia , afinal , esse é o papel de um engenheiro. Os desafios são muitos, mas o que aprendemos nesses meses é que com paciência e dedicação, sempre há resoluções! Agradeço grandemente , Prof. Rondinelli!

### Franciele Rodrigues Neves
1. Pra mim, a parte mais difícil foi transformar a ideia em algoritmo. No começo parecia simples: é só calcular o gasto de cada aparelho. Mas, na hora de escrever o pseudocódigo, apareceram detalhes que eu nem tinha pensado, como o que fazer se a pessoa digitar letra no lugar de número ou apertar Enter sem digitar nada. O que me ajudou foi pegar papel e simular o programa como se eu fosse o usuário, passo a passo, até as coisas fazerem sentido.

2. O conceito que mais ficou claro pra mim foi a abstração. Na teoria parecia algo meio vago. Quando a gente decidiu ignorar bandeira tarifária, imposto e standby, entendi que abstrair é escolher o que importa pra resolver o problema, e não fazer de qualquer jeito. Sem isso o projeto nunca teria fim.

3. Eu acrescentaria a divisão da conta entre moradores, porque é um problema bem real pra quem mora em república. Também acho que valeria incluir as bandeiras tarifárias, já que elas mudam bastante o valor no fim do mês. E, quem sabe, uma versão com tela, pra quem não se sente à vontade usando o terminal.

Professor, muito obrigada por todo o ensinamento, pela paciência e pela dedicação ao longo das aulas. Aprendi muito com você e sou grata por todo o apoio e conhecimento compartilhados. Seu trabalho fez diferença na minha formação. 

### Arthur Felipe Oliveira Silva
Ao longo da disciplina, percebi que o aprendizado vai muito além da parte de códigos. Aprendi a importância de estender o estudo para fora da sala de aula. Usar a aula como base e, depois, aprofundar o conteúdo por conta própria. Entendi que aprender não termina quando a aula acaba.

Também foi muito valioso ver como o conhecimento pode ser aplicado na prática. O professor usava exemplos do dia a dia para ensinar o pensamento computacional e promovia reflexões sobre o motivo de aprendermos certos conteúdos, como a fórmula de Bhaskara. Um exemplo que ficou marcado foi o de arrumar o quarto, para explicar a decomposição, ele mostrou que, em vez de tentar arrumar tudo de uma vez, é mais fácil resolver uma coisa de cada vez. Isso me mostrou que o que vi na disciplina é algo que levarei comigo para a vida.

Na prática, a disciplina me ensinou a analisar um problema com calma, a raciocinar passo a passo, a ter paciência quando o código não funciona de primeira e, principalmente, a decompor um problema grande em partes menores para resolvê-lo da melhor maneira possível. Aprendi que programar exige planejamento e persistência, e não apenas escrever linhas de código.

Por fim, a disciplina ampliou a minha forma de ver a programação e mudou a maneira como encaro os desafios, tanto na vida acadêmica quanto fora dela. Sou grato ao professor pela dedicação e por todo o conhecimento compartilhado.

### Cayo Felipe Moura luz Ferreira 
dentro do projeto , a parte mais difícil foi o código, principalmente a validação de entrada, com while, try/except e as condições. Lidei com isso estudando mais, testando o programa aos poucos, errando e corrigindo, e pedindo ajuda ao grupo. Cada erro resolvido me dava mais confiança para seguir em frente. O conceito que ficou mais claro depois de aplicá-lo em um problema real foi a validação de entrada com laço de repetição. Na teoria, o while True com try/except parecia abstrato. Quando percebi que o programa travava ao digitar 0,85 com vírgula, entendi por que existe o tratamento de erro e por que o .replace(",", ".") faz diferença. Aprendi que um programa precisa pensar no usuário real, que erra, digita de formas diferentes e não segue o que o programador imaginou.
Se o projeto continuasse, eu acrescentaria as bandeiras tarifárias (verde, amarela e vermelha), que mudam o valor da conta conforme o mês, e a divisão da conta entre moradores, para que cada pessoa veja quanto deve pagar de acordo com o seu consumo. Também guardaria o histórico de consumo em um arquivo, para acompanhar a evolução mês a mês. Assim, o programa ficaria mais útil na vida real, em casa e em repúblicas de estudantes.
### Caio Denis Silva Sena
Ao longo da disciplina de Fundamentos da Computação, tive a oportunidade de conhecer e compreender melhor diversos conceitos importantes da área da tecnologia e da computação. Considero que foi uma disciplina muito importante para minha formação acadêmica, pois me proporcionou conhecimentos que antes eu não tinha ou conhecia apenas superficialmente.

Durante as aulas, estudamos conteúdos como pensamento computacional, lógica de programação, algoritmos, sistemas de numeração, conversão de bases, tabela ASCII, hardware, ciclo de vida de software e estruturas de dados. Também tivemos contato com a linguagem de programação Python, desenvolvendo atividades práticas envolvendo variáveis, condicionais, estruturas de repetição, listas, dicionários e operações de CRUD.

No início, alguns assuntos foram um pouco difíceis de compreender, principalmente a lógica de programação, as conversões de bases numéricas e a resolução de problemas por meio de algoritmos. Entretanto, com as explicações e a realização das atividades práticas, fui conseguindo entender melhor os conteúdos e desenvolver meu raciocínio lógico.

Um dos aspectos que mais gostei foi aprender a utilizar a programação para resolver problemas do cotidiano, como na criação de calculadoras e sistemas simples de controle de despesas. Isso me ajudou a perceber que a computação não está presente apenas nos computadores, mas também em diversas situações do nosso dia a dia.

De modo geral, considero que a disciplina foi uma experiência bastante positiva e enriquecedora. Além dos conhecimentos técnicos adquiridos, aprendi a ter mais paciência, atenção e capacidade de raciocínio para solucionar problemas. Acredito que os assuntos estudados serão importantes para as próximas disciplinas e para minha futura atuação profissional na área de Ciência e Tecnologia.
Trabalho Desenvolvido por Franciele
