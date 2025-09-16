'''Calculador com while'''

def calcular(num_1, num_2, operador):
    operacoes = {
        '+': num_1 + num_2,
        '-': num_1 - num_2,
        '*': num_1 * num_2,
        '/': num_1 / num_2 if num_2 != 0 else 'Não se pode dividir por Zero'
    }
    return operacoes.get(operador, 'Operador inválido!')

while True:
    try:
        num_1 = float(input('Digite um número: '))
        num_2 = float(input('Digite outro número: '))
    except ValueError:
        print('Um ou ambos os números são inválidos! Vamos tentar outra vez!')
        continue

    operador = input('Digite o operador (+-*/): ')

    if len(operador) > 1:
        print('Você deve digitar apenas UM operador! Vamos de novo...')
        continue

    if operador not in '+-*/':
        print('Operador inválido! Vamos de novo...')
        continue

    resultado = calcular(num_1, num_2, operador)
    print(f'{num_1} {operador} {num_2} = {resultado}'.replace('.',','))

    if input('Deseja sair? [s]im ').lower().startswith('s'):
        print('Tchau, tchau!')
        break