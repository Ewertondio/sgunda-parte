
cont= 0

nome=str(input("digite seu nome:"))
peso=float(input("digite seu peso: "))
altura=float(input("digite sua altura: "))
especialidade=int(input("""
                        escolha um numero
                        especialidades:
               1=fisica de particula
               2= fisico termonuclear
               3= manutenção
               4= medico
               5= analista
               """))

while True:
    if especialidade==1:
        print("dirija-se a sala 525!")
    cont+=1
    if cont >=5:
        break

    if especialidade < 1 or especialidade > 5:
        print(" numero fora do intervalo! Tente entre 1 e 10.")
        continue

    if especialidade==2:
        print(" dirija-se para a sala de unidade de combustão!")
        break
    elif especialidade==3:
        print("dirija-se a sala de reparos!")
        break
    elif especialidade==4:
        print("dirija-se a sala de enfermaria!")

    else:
        print("dirija-se a sala de TI")
        break
        
# random é um módulo, não uma função nem um método.