# Monitor de Criptomoedas em Tempo Real

Um aplicativo web desenvolvido com Streamlit que monitora preços de criptomoedas em tempo real usando a API da Binance.

## 🎯 Contexto de Criação do Projeto

### Objetivo Principal
O objetivo central foi desenvolver um aplicativo web em Python com Streamlit que mostre preços em tempo real de criptomoedas usando a API da Binance. Este aplicativo permite que usuários acompanhem o mercado de criptoativos de forma interativa, personalizada e atualizada em tempo real.

### Prompt Utilizado
O projeto foi desenvolvido a partir do seguinte prompt:

> *"Desenvolva um aplicativo web em Python com Streamlit que mostre preços em tempo real de criptomoedas usando a API da Binance. • O usuário deve poder selecionar quais moedas acompanhar. • O app deve mostrar gráficos de velas e alertas sonoros quando o preço ultrapassar um valor configurado pelo usuário."*

### Ferramenta de Desenvolvimento: Windsurf IDE

#### O que é o Windsurf?
O **Windsurf** é uma IDE de próxima geração criada para o **Vibe Coding**, que integra Inteligência Artificial ao processo de desenvolvimento. Ele permite que desenvolvedores trabalhem em um fluxo de cocriação com IA, acelerando a prototipação e simplificando a escrita de código.

#### Por que usar o Windsurf neste projeto?
- **Produtividade Aumentada**: Acelera a criação do app em Python + Streamlit com sugestões de código inteligentes
- **Experiência Focada em Vibe Coding**: A IDE foi desenhada para que o desenvolvedor descreva o "o quê" deseja, enquanto a IA auxilia no "como" implementar
- **Assistência Contextual**: Identifica padrões no projeto e sugere melhorias de performance, boas práticas e refatorações
- **Iteração Rápida**: Permite testar hipóteses e funcionalidades de forma ágil, essencial no desenvolvimento de aplicações que dependem de dados em tempo real

#### Aplicação no Projeto:
- Configuração inicial da integração com a API da Binance
- Criação de componentes no Streamlit para interface responsiva e intuitiva
- Auxílio na implementação dos gráficos de velas e da lógica de alertas sonoros configuráveis
- Sugestões de refatoração e documentação automática durante o ciclo de desenvolvimento

## 🚀 Funcionalidades Implementadas

### Funcionalidades Essenciais
- **📊 Preços em Tempo Real**: Exibe preços de criptomoedas em tempo real usando a API da Binance, garantindo informações sempre atualizadas
- **💰 Seleção de Moedas pelo Usuário**: Cada usuário pode selecionar quais moedas acompanhar, tornando a experiência personalizada
- **📈 Gráficos de Velas**: Fundamentais para análise técnica, fornecendo clareza sobre a movimentação de preços
- **🔔 Alertas Sonoros**: Disparados quando o preço ultrapassar um valor configurado pelo usuário, ajudando na gestão de risco e oportunidades
- **⚡ Atualização Automática**: Refresh configurável dos dados sem necessidade de monitoramento constante da tela

### Recursos Adicionais
- Interface intuitiva com sidebar para configurações
- Métricas coloridas mostrando variação percentual
- Estatísticas 24h (máxima, mínima, volume, variação)
- Múltiplos intervalos de tempo para gráficos (1m, 5m, 15m, 1h, 4h, 1d)
- Suporte a 10 criptomoedas populares (BTC, ETH, BNB, ADA, XRP, SOL, DOT, DOGE, AVAX, MATIC)

## 📦 Instalação

1. Clone o repositório
2. Instale as dependências:
```bash
pip install --user -r requirements.txt
```

3. Execute o aplicativo:
```bash
streamlit run app.py
```

Se no seu ambiente local o comando acima não funcionar, execute o comando abaixo:
```bash
python -m streamlit run app.py
```

## 🎮 Como usar

1. Selecione as criptomoedas que deseja monitorar
2. Configure os valores de alerta para cada moeda
3. Visualize os gráficos em tempo real
4. Receba alertas sonoros quando os preços atingirem os valores configurados
5. Ajuste o intervalo de atualização conforme sua necessidade

## 🛠️ Tecnologias Utilizadas

- **Python** - Linguagem de programação principal
- **Streamlit** - Framework web para interface do usuário
- **Binance API** - Fonte de dados de criptomoedas em tempo real
- **Plotly** - Biblioteca para gráficos interativos
- **Pygame** - Para alertas sonoros
- **Pandas** - Manipulação de dados
- **NumPy** - Computação numérica

## 🔑 Pontos Chave do Desenvolvimento

- **Integração com a API da Binance**: Essencial para obter dados de preço em tempo real
- **Interface do Usuário com Streamlit**: Clara, intuitiva e permite personalização
- **Lógica de Alerta**: Implementação precisa dos alertas sonoros baseados em limites definidos pelo usuário
- **Visualização de Dados**: Renderização eficiente e responsiva dos gráficos de velas para análise técnica
