n1= int(input('digite um numero de 0 a 9999: '))
print('processando tal numero...')

u = n1 // 1 % 10
d = n1 // 10 % 10
c = n1 // 100 % 10
m = n1 // 1000 % 10

print(f'esse numero tem {u} unidades')
print(f' esse numero tem {d} dezenas')
print(f'esse numero tem {c} centenas')
print(f'esse numero tem {m} milhar')