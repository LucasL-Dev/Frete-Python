ValorCompra = int(input("Qual o valor da compra?"))
ProgramaFidelidade = str(input("Está cadastrado no programa de fidelidade?"))

if (ValorCompra >= 100) and (ProgramaFidelidade == "Sim"):
    print ("Frete grátis aplicado!")
else:
    print ("Frete não disponível gratuitamente.")