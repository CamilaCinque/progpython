while True:

    nome = input("informe seu nome: ")
    plano = int(input("informe seu plano (1 - bronze | 2 - prata | 3 - ouro): "))

    if plano < 1 or plano > 3:

        print("valor inválido, tente novamente.")
        break



    else:    

        valor = float(input('informe o valor gasto nesse mês: '))

        match plano:
            case 1:
                if valor > 150:
                    valor_desconto = valor * 0.08
                    print(f"o cliente {nome}, plano bronze, receberá um desconto de 8% no proximo mês: R${valor_desconto}.")

                elif valor > 350:
                    desconto = 0.12
                    print(f"o cliente {nome}, plano bronze, receberá um desconto de 12% no proximo mês. neste mês, o valor com o desconto aplicado será de: {valor - (valor * desconto)}")

                elif valor > 500:
                    print(f"o cliente {nome}, plano bronze, foi promovido a prata")

                elif valor < 50:
                    print(f"o cliente {nome}, plano bronze, está com engajamento baixo")

            case 2:
                if valor > 400:
                    print(f"o cliente {nome}, plano prata, receberá um desconto de 10% no proximo mês" )
                elif valor > 700:
                    print(f"o cliente {nome}, plano prata, receberá umdesconto de 18% no proximo mês")
                elif valor > 1200:
                    print(f"o cliente {nome}, plano prata, foi promovido a ouro")
                elif valor < 150:
                    print(f"o cliente {nome}, plano prata, corre o risco de voltar para bronze")

            case 3:
                if valor > 800:
                    print(f"o cliente {nome}, plano ouro, receberá um desconto de 15% no próximo mês" )
                elif valor > 1200:
                    print(f"o cliente {nome}, plano ouro, receberá um desconto de 25% no próximo mês")
                elif valor > 2500:
                    print(f"o cliente {nome}, plano ouro, ganhou combo vitalício por um mês")
                elif valor < 300:
                    print(f"o cliente {nome}, plano ouro, corre o risco de voltar para prata")   

            case _:
                print("valor inválido, tente novamente.")            