import os
import sys

# Garante nbformat instalado
try:
    import nbformat as nbf
except Exception:
    import subprocess
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', 'nbformat'])
    import nbformat as nbf


def md(text: str):
    return nbf.v4.new_markdown_cell(text)


def code(text: str):
    return nbf.v4.new_code_cell(text)


def build_notebook():
    nb = nbf.v4.new_notebook()
    # Metadados conforme especificação do usuário
    nb["metadata"] = {
        "colab": {"provenance": []},
        "kernelspec": {"name": "python3", "display_name": "Python 3"},
        "language_info": {"name": "python"},
    }

    cells = []

    # Aula 1
    cells.append(md("## Aula 1"))
    cells.append(md(
        """**Problema:** Calculadora de Orçamento Pessoal

Crie um sistema simples para calcular as despesas mensais de uma pessoa e o percentual de economia com base no salário informado. O objetivo é praticar entrada e saída de dados, conversão de tipos e formatação de strings.

**Conceitos abordados:**
* `print()`, `input()`
* Conversão de tipos com `float()`
* F-strings para formatação

**Entrada:**
* Nome do usuário
* Salário mensal (R$)
* Gastos com moradia, alimentação, transporte e outros

**Saída:**
* Resumo financeiro com total de gastos, sobra e percentual de economia
* Alerta se os gastos ultrapassarem 80% do salário"""
    ))
    cells.append(code(
        """# Calculadora de orçamento mensal com validação e formatação

def obter_float_positivo(mensagem):
    '''
    Lê um número de ponto flutuante não negativo do usuário, repetindo em caso de erro.
    '''
    while True:
        valor_str = input(mensagem)
        try:
            valor = float(valor_str.replace(',', '.'))
            if valor < 0:
                print('Valor não pode ser negativo. Tente novamente.')
                continue
            return valor
        except ValueError:
            print('Entrada inválida. Digite apenas números.')

print('=== CALCULADORA DE ORÇAMENTO MENSAL ===')
nome = input('Qual seu nome? ')

salario = 0.0
while salario <= 0:
    salario = obter_float_positivo('Qual seu salário mensal? R$ ')
    if salario == 0:
        print('O salário deve ser maior que zero.')

aluguel = obter_float_positivo('Quanto gasta com moradia? R$ ')
alimentacao = obter_float_positivo('Quanto gasta com alimentação? R$ ')
transporte = obter_float_positivo('Quanto gasta com transporte? R$ ')
outros = obter_float_positivo('Gastos diversos (opcional, 0 caso não tenha): R$ ')

total_gastos = aluguel + alimentacao + transporte + outros
sobra = salario - total_gastos
percentual_economia = (sobra / salario) * 100
comprometimento = (total_gastos / salario) * 100

print(f"\n=== RESUMO FINANCEIRO DE {nome.upper()} ===")
print(f'Salário: R$ {salario:.2f}')
print(f'Total de gastos: R$ {total_gastos:.2f}')
print(f'Sobra no mês: R$ {sobra:.2f}')
print(f'Percentual poupado: {percentual_economia:.1f}%')

if comprometimento >= 100:
    print('❌ Atenção: seus gastos superaram o salário!')
elif comprometimento >= 80:
    print('⚠️ Alerta: gastos acima de 80% do salário. Reavalie despesas.')
else:
    print('✅ Boa! Seus gastos estão sob controle.')
"""
    ))
    cells.append(md(
        """### Desafio

Adicione mais categorias de gastos (lazer, educação, saúde) e gere alertas específicos por categoria quando alguma ultrapassar um limite definido (por exemplo, lazer > 15% do salário)."""
    ))

    # Aula 2
    cells.append(md("## Aula 2"))
    cells.append(md(
        """**Problema:** Sistema de Recomendações por Clima

Crie um sistema que recomende atividades com base na temperatura e na ocorrência de chuva. O objetivo é praticar condicionais e operadores lógicos.

**Conceitos abordados:**
* `if`, `elif`, `else`
* Operadores de comparação e lógicos
* Validação simples de entrada

**Entrada:**
* Temperatura em °C
* Indicação se está chovendo (sim/não)

**Saída:**
* Recomendação textual de atividade para o dia"""
    ))
    cells.append(code(
        """# Sistema de recomendação de atividades por clima

def obter_float(mensagem):
    while True:
        dado = input(mensagem)
        try:
            return float(dado.replace(',', '.'))
        except ValueError:
            print('Entrada inválida. Tente de novo.')

def obter_sim_nao(mensagem):
    while True:
        resp = input(mensagem).strip().lower()
        if resp in ('s', 'sim'):
            return True
        if resp in ('n', 'nao', 'não'):
            return False
        print('Responda com s/n (sim ou não).')

temperatura = obter_float('Qual a temperatura hoje (°C)? ')
chovendo = obter_sim_nao('Está chovendo? (s/n): ')

print('\n=== RECOMENDAÇÃO DO DIA ===')
if temperatura < 15:
    if chovendo:
        print('🏠 Dia perfeito para ficar em casa com um chocolate quente!')
    else:
        print('🧥 Vista um casaco e aproveite o ar fresco!')
elif temperatura <= 25:
    if chovendo:
        print('☔ Leve um guarda-chuva se precisar sair!')
    else:
        print('🚶 Temperatura ideal para uma caminhada!')
else:
    if chovendo:
        print('🌧️ Chuva de verão! Aproveite para relaxar em casa.')
    else:
        print('☀️ Dia perfeito para atividades ao ar livre!')
"""
    ))
    cells.append(md(
        """### Desafio

Estenda o sistema para considerar também a umidade do ar (%) e a velocidade do vento (km/h). Ajuste as recomendações com base nessas variáveis (ex.: umidade muito alta sugere ambientes climatizados; vento forte desaconselha atividades ao ar livre)."""
    ))

    # Aula 3
    cells.append(md("## Aula 3"))
    cells.append(md(
        """**Problema:** Organizador de Tarefas

Crie um organizador de tarefas com prioridades (urgentes e normais), que permita adicionar, listar e concluir tarefas. O objetivo é praticar listas, laços e métodos de lista.

**Conceitos abordados:**
* Listas e seus métodos (`append`, `pop`)
* Laços `while` e `for`
* Estrutura de menu interativo

**Entrada:**
* Comandos do usuário via menu textual

**Saída:**
* Listas de tarefas e confirmações de operações"""
    ))
    cells.append(code(
        """# Organizador de tarefas com prioridades e conclusão

tarefas_urgentes = []
tarefas_normais = []
tarefas_concluidas = []

def mostrar_menu():
    print('\n=== ORGANIZADOR DE TAREFAS ===')
    print('1. Adicionar tarefa urgente')
    print('2. Adicionar tarefa normal')
    print('3. Concluir tarefa')
    print('4. Ver todas as tarefas')
    print('5. Sair')

def adicionar_tarefa(lista, tarefa):
    lista.append(tarefa)
    print(f"✅ Tarefa '{tarefa}' adicionada!")

def concluir_tarefa():
    print('Escolha a lista: (u)rgente ou (n)ormal')
    lista_escolha = input('Lista: ').strip().lower()
    if lista_escolha.startswith('u'):
        lista = tarefas_urgentes
    else:
        lista = tarefas_normais
    if not lista:
        print('❌ Lista vazia.')
        return
    for i, t in enumerate(lista, 1):
        print(f'  {i}. {t}')
    try:
        idx = int(input('Número da tarefa a concluir: ')) - 1
        tarefa = lista.pop(idx)
        tarefas_concluidas.append(tarefa)
        print(f'✅ Concluída: {tarefa}')
    except (ValueError, IndexError):
        print('Entrada inválida.')

def mostrar_tarefas():
    print(f'\n🔥 URGENTES ({len(tarefas_urgentes)}):')
    for i, tarefa in enumerate(tarefas_urgentes, 1):
        print(f'  {i}. {tarefa}')
    print(f'\n📝 NORMAIS ({len(tarefas_normais)}):')
    for i, tarefa in enumerate(tarefas_normais, 1):
        print(f'  {i}. {tarefa}')
    print(f'\n✅ CONCLUÍDAS ({len(tarefas_concluidas)}):')
    for tarefa in tarefas_concluidas[-5:]:
        print(f'  ✓ {tarefa}')

# Loop principal
while True:
    mostrar_menu()
    opcao = input('\nEscolha uma opção: ').strip()
    if opcao == '1':
        tarefa = input('Descreva a tarefa urgente: ')
        adicionar_tarefa(tarefas_urgentes, tarefa)
    elif opcao == '2':
        tarefa = input('Descreva a tarefa normal: ')
        adicionar_tarefa(tarefas_normais, tarefa)
    elif opcao == '3':
        concluir_tarefa()
    elif opcao == '4':
        mostrar_tarefas()
    elif opcao == '5':
        print('👋 Até logo! Mantenha-se produtivo!')
        break
    else:
        print('Opção inválida.')
"""
    ))
    cells.append(md(
        """### Desafio

Adicione datas limite (deadlines) para as tarefas e mostre alertas quando a data estiver próxima. Opcionalmente, implemente uma notificação simples ao iniciar o programa mostrando tarefas vencidas."""
    ))

    # Aula 4
    cells.append(md("## Aula 4"))
    cells.append(md(
        """**Problema:** Controle de Estoque Doméstico

Crie um sistema para controlar o estoque da despensa por categoria usando dicionários e estruturas aninhadas.

**Conceitos abordados:**
* Dicionários e métodos (`keys`, `values`, `items`)
* Estruturas aninhadas (dicionário dentro de dicionário)
* CRUD básico em memória

**Entrada:**
* Ações do usuário via menu (adicionar, usar, listar)

**Saída:**
* Listagem organizada do estoque com quantidades, unidades e validade"""
    ))
    cells.append(code(
        """# Sistema de controle de estoque da despensa

despensa = {
    'alimentos': {
        'arroz': {'quantidade': 2.0, 'unidade': 'kg', 'validade': '2024-12-31'},
        'feijao': {'quantidade': 1.0, 'unidade': 'kg', 'validade': '2024-11-15'},
        'macarrao': {'quantidade': 5.0, 'unidade': 'pacotes', 'validade': '2025-03-20'}
    },
    'limpeza': {
        'detergente': {'quantidade': 3.0, 'unidade': 'unidades', 'validade': '2025-06-10'},
        'sabao_po': {'quantidade': 1.0, 'unidade': 'kg', 'validade': '2024-10-30'}
    }
}

def mostrar_estoque():
    print('\n=== ESTOQUE DA DESPENSA ===')
    for categoria, itens in despensa.items():
        print(f"\n📦 {categoria.upper()}:")
        for item, dados in itens.items():
            print(f"  • {item}: {dados['quantidade']} {dados['unidade']} (vence: {dados['validade']})")

def adicionar_item():
    categoria = input('Categoria (alimentos/limpeza/outra): ').strip().lower()
    if categoria not in despensa:
        despensa[categoria] = {}
    item = input('Nome do item: ').strip().lower()
    quantidade = 0.0
    while quantidade <= 0:
        try:
            quantidade = float(input('Quantidade (use . como separador decimal): '))
        except ValueError:
            print('Valor inválido.')
    unidade = input('Unidade (kg, unidades, pacotes, etc.): ').strip()
    validade = input('Data de validade (AAAA-MM-DD): ').strip()
    despensa[categoria][item] = {
        'quantidade': quantidade,
        'unidade': unidade,
        'validade': validade
    }
    print(f'✅ {item} adicionado ao estoque!')

def usar_item():
    categoria = input('Categoria: ').strip().lower()
    item = input('Item a usar: ').strip().lower()
    if categoria in despensa and item in despensa[categoria]:
        atual = float(despensa[categoria][item]['quantidade'])
        try:
            uso = float(input(f'Quanto usar de {item}? '))
        except ValueError:
            print('Valor inválido.')
            return
        if 0 < uso <= atual:
            despensa[categoria][item]['quantidade'] = round(atual - uso, 3)
            print(f"✅ Usado {uso} {despensa[categoria][item]['unidade']} de {item}")
        else:
            print('❌ Quantidade inválida ou insuficiente no estoque!')
    else:
        print('❌ Item não encontrado!')

def menu_estoque():
    print('\n=== CONTROLE DE ESTOQUE ===')
    print('1. Mostrar estoque')
    print('2. Adicionar item')
    print('3. Usar item')
    print('4. Sair')
    escolha = input('Escolha: ').strip()
    if escolha == '1':
        mostrar_estoque()
    elif escolha == '2':
        adicionar_item()
    elif escolha == '3':
        usar_item()
    elif escolha == '4':
        return False
    else:
        print('Opção inválida.')
    return True

while menu_estoque():
    input('\nPressione Enter para continuar...')
"""
    ))
    cells.append(md(
        """### Desafio

Implemente alertas para produtos próximos do vencimento (por exemplo, faltando 7 dias) e destaque-os na listagem."""
    ))

    # Aula 5
    cells.append(md("## Aula 5"))
    cells.append(md(
        """**Problema:** Sistema de Conversões e Cálculos

Crie uma calculadora multifuncional que realize conversões de temperatura, cálculo de IMC e cálculo de gasto de combustível.

**Conceitos abordados:**
* Definição de funções com `def` e docstrings
* Parâmetros, retorno e escopo
* Organização por funções e menu

**Entrada:**
* Opção do menu e valores numéricos conforme a necessidade

**Saída:**
* Resultados formatados de cada cálculo"""
    ))
    cells.append(code(
        """# Sistema de conversões e cálculos úteis

def celsius_para_fahrenheit(celsius):
    '''Converte temperatura de Celsius para Fahrenheit.'''
    return (celsius * 9 / 5) + 32

def fahrenheit_para_celsius(fahrenheit):
    '''Converte temperatura de Fahrenheit para Celsius.'''
    return (fahrenheit - 32) * 5 / 9

def calcular_imc(peso, altura):
    '''Calcula o Índice de Massa Corporal e retorna (imc, categoria).'''
    imc = peso / (altura ** 2)
    if imc < 18.5:
        categoria = 'Abaixo do peso'
    elif imc < 25:
        categoria = 'Peso normal'
    elif imc < 30:
        categoria = 'Sobrepeso'
    else:
        categoria = 'Obesidade'
    return imc, categoria

def calcular_combustivel(distancia, consumo_km_l, preco_litro):
    '''Calcula o gasto de combustível para uma viagem.'''
    litros_necessarios = distancia / consumo_km_l
    custo_total = litros_necessarios * preco_litro
    return {
        'distancia': distancia,
        'litros': round(litros_necessarios, 2),
        'custo': round(custo_total, 2),
        'custo_por_km': round(custo_total / max(distancia, 1), 3),
    }

def menu_conversoes():
    print('\n=== CALCULADORA MULTIFUNCIONAL ===')
    print('1. Converter °C para °F')
    print('2. Converter °F para °C')
    print('3. Calcular IMC')
    print('4. Calcular gasto de combustível')
    print('5. Sair')
    escolha = input('\nEscolha uma opção: ').strip()
    if escolha == '1':
        temp = float(input('Temperatura em °C: '))
        resultado = celsius_para_fahrenheit(temp)
        print(f'{temp}°C = {resultado:.1f}°F')
    elif escolha == '2':
        temp = float(input('Temperatura em °F: '))
        resultado = fahrenheit_para_celsius(temp)
        print(f'{temp}°F = {resultado:.1f}°C')
    elif escolha == '3':
        peso = float(input('Peso (kg): '))
        altura = float(input('Altura (m): '))
        imc, categoria = calcular_imc(peso, altura)
        print(f'IMC: {imc:.1f} - {categoria}')
    elif escolha == '4':
        distancia = float(input('Distância da viagem (km): '))
        consumo = float(input('Consumo do veículo (km/l): '))
        preco = float(input('Preço do combustível (R$/l): '))
        resultado = calcular_combustivel(distancia, consumo, preco)
        print('\n=== RESULTADO DA VIAGEM ===')
        print(f"Distância: {resultado['distancia']} km")
        print(f"Combustível necessário: {resultado['litros']} litros")
        print(f"Custo total: R$ {resultado['custo']:.2f}")
        print(f"Custo por km: R$ {resultado['custo_por_km']:.3f}")
    elif escolha == '5':
        return False
    else:
        print('Opção inválida.')
    return True

while menu_conversoes():
    input('\nPressione Enter para continuar...')
"""
    ))
    cells.append(md(
        """### Desafio

Adicione conversões de moedas (com taxa informada pelo usuário) e de unidades (ex.: km↔milhas). Salve um histórico simples das operações realizadas em um arquivo texto."""
    ))

    # Aula 6
    cells.append(md("## Aula 6"))
    cells.append(md(
        """**Problema:** Diário Digital

Implemente um diário digital com escrita e leitura de entradas em arquivo, incluindo estatísticas simples de humor.

**Conceitos abordados:**
* Leitura e escrita de arquivos (modo texto)
* Módulo `datetime` e formatação de datas
* Tratamento básico de erros com `try/except`

**Entrada:**
* Dados textuais do dia (humor, clima, atividades, etc.)

**Saída:**
* Arquivo com entradas e estatísticas de humor"""
    ))
    cells.append(code(
        """# Diário digital com estatísticas de humor

import datetime

def criar_entrada_diario():
    '''Cria uma nova entrada no diário.'''
    data_hoje = datetime.date.today()
    data_formatada = data_hoje.strftime('%d/%m/%Y')
    print(f'\n=== DIÁRIO DIGITAL - {data_formatada} ===')
    humor = input('Como você está se sentindo? (1-5, onde 5=ótimo): ')
    clima = input('Como está o tempo? ')
    atividades = input('O que você fez hoje? ')
    aprendizado = input('O que aprendeu hoje? ')
    gratidao = input('Pelo que é grato hoje? ')
    reflexao = input('Alguma reflexão especial? ')
    entrada = f"\n{'='*50}\nDATA: {data_formatada}\nHUMOR: {humor}/5\nTEMPO: {clima}\n{'='*50}\n\nATIVIDADES DO DIA:\n{atividades}\n\nAPRENDIZADO:\n{aprendizado}\n\nGRATIDÃO:\n{gratidao}\n\nREFLEXÃO:\n{reflexao}\n\n{'='*50}\n"
    nome_arquivo = f'diario_{data_hoje.year}.txt'
    try:
        with open(nome_arquivo, 'a', encoding='utf-8') as arquivo:
            arquivo.write(entrada)
        print(f'✅ Entrada salva em {nome_arquivo}')
    except Exception as e:
        print(f'❌ Erro ao salvar: {e}')

def ler_diario():
    '''Lê entradas anteriores do diário por ano.'''
    ano = input('Qual ano deseja ler? (ex: 2024): ')
    nome_arquivo = f'diario_{ano}.txt'
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            conteudo = arquivo.read()
        if conteudo:
            print(f'\n=== DIÁRIO DE {ano} ===')
            print(conteudo)
        else:
            print(f'❌ Nenhuma entrada encontrada para {ano}')
    except FileNotFoundError:
        print(f'❌ Arquivo {nome_arquivo} não encontrado')
    except Exception as e:
        print(f'❌ Erro ao ler arquivo: {e}')

def estatisticas_humor():
    '''Analisa o humor ao longo do tempo para um ano.'''
    ano = input('Analisar humor de qual ano? ')
    nome_arquivo = f'diario_{ano}.txt'
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            linhas = arquivo.readlines()
        humores = []
        for linha in linhas:
            if linha.startswith('HUMOR: '):
                humor = linha.replace('HUMOR: ', '').replace('/5\n', '')
                try:
                    humores.append(int(humor))
                except ValueError:
                    pass
        if humores:
            media_humor = sum(humores) / len(humores)
            melhor_humor = max(humores)
            pior_humor = min(humores)
            print(f'\n=== ESTATÍSTICAS DE HUMOR - {ano} ===')
            print(f'Total de entradas: {len(humores)}')
            print(f'Humor médio: {media_humor:.1f}/5')
            print(f'Melhor dia: {melhor_humor}/5')
            print(f'Pior dia: {pior_humor}/5')
        else:
            print('❌ Nenhum dado de humor encontrado')
    except FileNotFoundError:
        print('❌ Arquivo não encontrado')
    except Exception as e:
        print(f'❌ Erro: {e}')

def menu_diario():
    print('\n=== DIÁRIO DIGITAL ===')
    print('1. Nova entrada')
    print('2. Ler entradas anteriores')
    print('3. Estatísticas de humor')
    print('4. Sair')
    escolha = input('\nEscolha: ').strip()
    if escolha == '1':
        criar_entrada_diario()
    elif escolha == '2':
        ler_diario()
    elif escolha == '3':
        estatisticas_humor()
    elif escolha == '4':
        return False
    return True

while menu_diario():
    input('\nPressione Enter para continuar...')
"""
    ))
    cells.append(md(
        """### Desafio

Implemente busca por palavras-chave nas entradas e gere relatórios mensais (quantidade de entradas, humor médio, palavras mais citadas)."""
    ))

    # Aula 7
    cells.append(md("## Aula 7"))
    cells.append(md(
        """**Problema:** Controle de Exercícios

Implemente um sistema para registrar exercícios, calcular estatísticas e exibir um gráfico de progresso simples usando caracteres ASCII.

**Conceitos abordados:**
* Classes e objetos básicos
* Cálculos estatísticos simples
* Visualização com caracteres ASCII

**Entrada:**
* Dados de exercícios (tipo, duração, intensidade) via menu

**Saída:**
* Relatório semanal e gráfico de progresso textual"""
    ))
    cells.append(code(
        """# Controle de exercícios com análise e gráfico ASCII

import datetime

class ControleExercicios:
    def __init__(self):
        self.exercicios = []

    def adicionar_exercicio(self):
        data = datetime.date.today().strftime('%Y-%m-%d')
        tipo = input('Tipo de exercício (caminhada, corrida, academia, etc.): ')
        duracao = int(input('Duração em minutos: '))
        intensidade = int(input('Intensidade (1-5): '))
        exercicio = {
            'data': data,
            'tipo': tipo,
            'duracao': duracao,
            'intensidade': intensidade,
            'calorias': duracao * intensidade * 3,
        }
        self.exercicios.append(exercicio)
        print(f"✅ Exercício registrado! Queimou ~{exercicio['calorias']} calorias")

    def estatisticas_semanais(self):
        if not self.exercicios:
            print('❌ Nenhum exercício registrado ainda')
            return
        ultimos = self.exercicios[-7:]
        total_duracao = sum(ex['duracao'] for ex in ultimos)
        total_calorias = sum(ex['calorias'] for ex in ultimos)
        intensidade_media = sum(ex['intensidade'] for ex in ultimos) / len(ultimos)
        tipos_count = {}
        for ex in ultimos:
            tipos_count[ex['tipo']] = tipos_count.get(ex['tipo'], 0) + 1
        print('\n=== RELATÓRIO SEMANAL ===')
        print(f'Exercícios realizados: {len(ultimos)}')
        print(f'Tempo total: {total_duracao} minutos ({total_duracao//60}h {total_duracao%60}min)')
        print(f'Calorias queimadas: {total_calorias}')
        print(f'Intensidade média: {intensidade_media:.1f}/5')
        print('\n📊 TIPOS DE EXERCÍCIO:')
        for tipo, count in tipos_count.items():
            barra = '█' * count
            print(f'  {tipo}: {barra} ({count})')

    def grafico_progresso(self):
        if len(self.exercicios) < 2:
            print('❌ Precisa de pelo menos 2 exercícios para mostrar progresso')
            return
        print('\n=== GRÁFICO DE PROGRESSO (Últimos 10) ===')
        print('Calorias por exercício:')
        ultimos_10 = self.exercicios[-10:]
        max_calorias = max(ex['calorias'] for ex in ultimos_10)
        for i, ex in enumerate(ultimos_10, 1):
            barras = int((ex['calorias'] / max_calorias) * 20)
            grafico = '█' * barras
            print(f"{i:2d}. {grafico} {ex['calorias']} cal ({ex['tipo']})")

    def menu(self):
        print('\n=== CONTROLE DE EXERCÍCIOS ===')
        print('1. Registrar exercício')
        print('2. Estatísticas semanais')
        print('3. Gráfico de progresso')
        print('4. Sair')
        escolha = input('\nEscolha: ').strip()
        if escolha == '1':
            self.adicionar_exercicio()
        elif escolha == '2':
            self.estatisticas_semanais()
        elif escolha == '3':
            self.grafico_progresso()
        elif escolha == '4':
            return False
        return True

controle = ControleExercicios()
while controle.menu():
    input('\nPressione Enter para continuar...')
"""
    ))
    cells.append(md(
        """### Desafio

Implemente a persistência dos exercícios em arquivo (JSON) e um sistema de metas mensais (minutos totais, número de treinos). Mostre progresso em relação às metas."""
    ))

    # Aula 8
    cells.append(md("## Aula 8"))
    cells.append(md(
        """**Problema:** Projeto Final - Sistema de Gestão Pessoal Integrado

Crie uma aplicação integrada que una conceitos das aulas anteriores: entrada de dados, condicionais, listas, dicionários, funções, arquivos, classes e JSON.

**Conceitos abordados:**
* Integração de todos os conceitos
* JSON para persistência de dados
* Organização modular por métodos de classe

**Entrada:**
* Comandos do usuário via menu principal

**Saída:**
* Dashboard com resumo e módulos funcionais (finanças, tarefas, hábitos, metas)"""
    ))
    cells.append(code(
        """# Projeto Final: Gestor Pessoal Integrado

import json
import os
import datetime

class GestorPessoal:
    def __init__(self):
        self.arquivo_dados = 'gestor_pessoal.json'
        self.dados = self.carregar_dados()

    def carregar_dados(self):
        '''Carrega dados do arquivo JSON ou cria estrutura inicial.'''
        if os.path.exists(self.arquivo_dados):
            try:
                with open(self.arquivo_dados, 'r', encoding='utf-8') as arquivo:
                    return json.load(arquivo)
            except Exception:
                pass
        return {
            'financas': {'receitas': [], 'despesas': []},
            'tarefas': {'urgentes': [], 'normais': [], 'concluidas': []},
            'habitos': [],
            'metas': [],
            'configuracoes': {'nome_usuario': ''}
        }

    def salvar_dados(self):
        '''Salva dados no arquivo JSON.'''
        try:
            with open(self.arquivo_dados, 'w', encoding='utf-8') as arquivo:
                json.dump(self.dados, arquivo, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f'❌ Erro ao salvar: {e}')
            return False

    def configurar_usuario(self):
        '''Configura o nome do usuário na primeira execução.'''
        if not self.dados['configuracoes']['nome_usuario']:
            print('=== BEM-VINDO AO GESTOR PESSOAL ===')
            nome = input('Qual é o seu nome? ')
            self.dados['configuracoes']['nome_usuario'] = nome
            self.salvar_dados()
            print(f'Olá, {nome}! Vamos começar! 🎯')

    def dashboard(self):
        '''Mostra um resumo geral com finanças, tarefas, hábitos e metas.'''
        nome = self.dados['configuracoes']['nome_usuario'] or 'Usuário'
        print(f"\n{'='*50}")
        print(f'   DASHBOARD PESSOAL - {nome}')
        print(f"{'='*50}")
        receitas = sum(item['valor'] for item in self.dados['financas']['receitas'])
        despesas = sum(item['valor'] for item in self.dados['financas']['despesas'])
        saldo = receitas - despesas
        print('💰 FINANÇAS:')
        print(f'   Receitas: R$ {receitas:.2f}')
        print(f'   Despesas: R$ {despesas:.2f}')
        print(f'   Saldo: R$ {saldo:.2f}')
        urgentes = len(self.dados['tarefas']['urgentes'])
        normais = len(self.dados['tarefas']['normais'])
        concluidas = len(self.dados['tarefas']['concluidas'])
        print('\n✅ TAREFAS:')
        print(f'   Urgentes: {urgentes}')
        print(f'   Normais: {normais}')
        print(f'   Concluídas: {concluidas}')
        hoje = datetime.date.today().isoformat()
        habitos_hoje = len([h for h in self.dados['habitos'] if h.get('data') == hoje])
        print('\n🎯 HÁBITOS:')
        print(f'   Realizados hoje: {habitos_hoje}')
        metas_ativas = len([m for m in self.dados['metas'] if not m.get('concluida', False)])
        print('\n🏆 METAS:')
        print(f'   Metas ativas: {metas_ativas}')

    def gerenciar_financas(self):
        '''Módulo de gestão financeira: receitas, despesas e extrato simples.'''
        print('\n=== GESTÃO FINANCEIRA ===')
        print('1. Adicionar receita')
        print('2. Adicionar despesa')
        print('3. Ver extrato do mês')
        print('4. Voltar')
        opcao = input('Escolha: ').strip()
        hoje = datetime.date.today().isoformat()
        if opcao == '1':
            descricao = input('Descrição da receita: ')
            valor = float(input('Valor: R$ '))
            categoria = input('Categoria (salário, freelance, etc.): ')
            receita = {
                'data': hoje,
                'descricao': descricao,
                'valor': valor,
                'categoria': categoria,
            }
            self.dados['financas']['receitas'].append(receita)
            print(f'✅ Receita de R$ {valor:.2f} adicionada!')
        elif opcao == '2':
            descricao = input('Descrição da despesa: ')
            valor = float(input('Valor: R$ '))
            categoria = input('Categoria (alimentação, transporte, etc.): ')
            despesa = {
                'data': hoje,
                'descricao': descricao,
                'valor': valor,
                'categoria': categoria,
            }
            self.dados['financas']['despesas'].append(despesa)
            print(f'✅ Despesa de R$ {valor:.2f} registrada!')
        elif opcao == '3':
            mes_atual = datetime.date.today().strftime('%Y-%m')
            print(f'\n=== EXTRATO {mes_atual} ===')
            for tipo, itens in (
                ('Receitas', self.dados['financas']['receitas']),
                ('Despesas', self.dados['financas']['despesas']),
            ):
                print(f"\n{tipo}:")
                total = 0.0
                for it in itens:
                    if it['data'].startswith(mes_atual):
                        print(f" - {it['data']}: {it['descricao']} (R$ {it['valor']:.2f})")
                        total += it['valor']
                print(f' Total {tipo.lower()}: R$ {total:.2f}')
        self.salvar_dados()

    def gerenciar_tarefas(self):
        '''Módulo de gestão de tarefas com prioridades.'''
        print('\n=== GESTÃO DE TAREFAS ===')
        print('1. Adicionar tarefa urgente')
        print('2. Adicionar tarefa normal')
        print('3. Marcar como concluída')
        print('4. Ver todas as tarefas')
        print('5. Voltar')
        opcao = input('Escolha: ').strip()
        hoje = datetime.date.today().isoformat()
        if opcao == '1':
            tarefa = input('Descrição da tarefa urgente: ')
            self.dados['tarefas']['urgentes'].append({
                'descricao': tarefa,
                'criada_em': hoje,
            })
            print('🔥 Tarefa urgente adicionada!')
        elif opcao == '2':
            tarefa = input('Descrição da tarefa normal: ')
            self.dados['tarefas']['normais'].append({
                'descricao': tarefa,
                'criada_em': hoje,
            })
            print('📝 Tarefa normal adicionada!')
        elif opcao == '3':
            todas = self.dados['tarefas']['urgentes'] + self.dados['tarefas']['normais']
            if not todas:
                print('Sem tarefas a concluir.')
            else:
                for i, t in enumerate(todas, 1):
                    print(f" {i}. {t['descricao']}")
                try:
                    idx = int(input('Número da tarefa concluída: ')) - 1
                    tarefa = todas[idx]
                except Exception:
                    print('Entrada inválida.')
                    tarefa = None
                if tarefa:
                    if tarefa in self.dados['tarefas']['urgentes']:
                        self.dados['tarefas']['urgentes'].remove(tarefa)
                    else:
                        self.dados['tarefas']['normais'].remove(tarefa)
                    self.dados['tarefas']['concluidas'].append({
                        'descricao': tarefa['descricao'],
                        'concluida_em': hoje,
                    })
                    print('✅ Tarefa concluída!')
        elif opcao == '4':
            print(f"\n🔥 URGENTES ({len(self.dados['tarefas']['urgentes'])}):")
            for i, t in enumerate(self.dados['tarefas']['urgentes'], 1):
                print(f"   {i}. {t['descricao']}")
            print(f"\n📝 NORMAIS ({len(self.dados['tarefas']['normais'])}):")
            for i, t in enumerate(self.dados['tarefas']['normais'], 1):
                print(f"   {i}. {t['descricao']}")
            print(f"\n✅ CONCLUÍDAS ({len(self.dados['tarefas']['concluidas'])}):")
            for i, t in enumerate(self.dados['tarefas']['concluidas'], 1):
                print(f"   {i}. {t['descricao']}")
        self.salvar_dados()

    def gerenciar_habitos(self):
        '''Registra hábitos realizados no dia e mostra contagem.'''
        print('\n=== CONTROLE DE HÁBITOS ===')
        print('1. Registrar hábito realizado hoje')
        print('2. Ver hábitos de hoje')
        print('3. Voltar')
        opcao = input('Escolha: ').strip()
        hoje = datetime.date.today().isoformat()
        if opcao == '1':
            descricao = input('Descrição do hábito: ')
            self.dados['habitos'].append({
                'descricao': descricao,
                'data': hoje,
            })
            print('✅ Hábito registrado!')
        elif opcao == '2':
            de_hoje = [h for h in self.dados['habitos'] if h['data'] == hoje]
            if not de_hoje:
                print('Nenhum hábito hoje.')
            for i, h in enumerate(de_hoje, 1):
                print(f" {i}. {h['descricao']}")
        self.salvar_dados()

    def gerenciar_metas(self):
        '''Cria e acompanha metas simples.'''
        print('\n=== METAS ===')
        print('1. Criar meta')
        print('2. Listar metas')
        print('3. Concluir meta')
        print('4. Voltar')
        opcao = input('Escolha: ').strip()
        if opcao == '1':
            descricao = input('Descrição da meta: ')
            prazo = input('Prazo (AAAA-MM-DD): ')
            self.dados['metas'].append({
                'descricao': descricao,
                'prazo': prazo,
                'concluida': False,
            })
            print('🎯 Meta criada!')
        elif opcao == '2':
            if not self.dados['metas']:
                print('Sem metas cadastradas.')
            for i, m in enumerate(self.dados['metas'], 1):
                status = 'concluída' if m.get('concluida') else 'ativa'
                print(f" {i}. {m['descricao']} (prazo: {m['prazo']}) - {status}")
        elif opcao == '3':
            for i, m in enumerate(self.dados['metas'], 1):
                print(f" {i}. {m['descricao']}")
            try:
                idx = int(input('Número da meta concluída: ')) - 1
                self.dados['metas'][idx]['concluida'] = True
                print('✅ Meta concluída!')
            except Exception:
                print('Entrada inválida.')
        self.salvar_dados()

    def menu_principal(self):
        '''Menu principal da aplicação.'''
        self.configurar_usuario()
        while True:
            self.dashboard()
            print(f"\n{'='*50}")
            print('1. 💰 Gestão Financeira')
            print('2. ✅ Gestão de Tarefas')
            print('3. 🎯 Controle de Hábitos')
            print('4. 🏆 Metas')
            print('0. Sair')
            opcao = input('Escolha: ').strip()
            if opcao == '1':
                self.gerenciar_financas()
            elif opcao == '2':
                self.gerenciar_tarefas()
            elif opcao == '3':
                self.gerenciar_habitos()
            elif opcao == '4':
                self.gerenciar_metas()
            elif opcao == '0':
                print('Até logo!')
                break

app = GestorPessoal()
app.menu_principal()
"""
    ))
    cells.append(md(
        """### Desafio

Implemente exportação de relatórios (CSV/JSON) por módulo, login de múltiplos usuários e metas mensais com acompanhamento de progresso automático.

### Metodologia de Resolução de Problemas (5 etapas)

1. Entenda o problema: releia o enunciado, liste entradas e saídas.
2. Modele a solução: defina estruturas (listas, dicionários, classes).
3. Implemente em passos: comece pelo essencial e itere.
4. Teste com dados reais: valide entradas e trate erros.
5. Refatore e documente: melhore nomes, modularize e escreva docstrings."""
    ))

    nb["cells"] = cells
    return nb


def main():
    output_path = os.path.join('/workspace', 'curso_python_pratico.ipynb')
    nb = build_notebook()
    with open(output_path, 'w', encoding='utf-8') as f:
        nbf.write(nb, f)
    print(f'Notebook gerado em: {output_path}')


if __name__ == '__main__':
    main()