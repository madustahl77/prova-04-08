nome = input('Digite seu nome')

peso = int(input('Digite seu peso: '))

altura = float(input('Digite sua altura: '))
 
imc = peso/(altura*altura)

if imc <=18.5:
   print(nome, 'você está magro')

elif imc <=19:
    print(nome,'você está no peso ideal')

elif imc <25: 
    print(nome, 'você está acima do peso')

else:
  print(nome, 'você está obeso')