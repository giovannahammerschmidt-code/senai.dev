print("=== Lá no Polivalente===")
print(" " * 4, "Lanchonete")

nome_cliente = input("Por favor, digite seu nome: ")
print(f"Olá, {nome_cliente}")
print("=== NOSSO CARDÁPIO ===")
# para duplicar linha no vscode shift+ALT+seta para baixo
print("1. X-tudão - R$39.59")
print("2. Batata frita - R$15.00")
print("3. Refrigerante- R$8.59")
print("4. Coxinha - R$9.90")

# recebendo os pedidos 
print("\n Faça o seu pedido: ")
qtd_hamburguer = int(input("Quantos hamburgueres você quer? "))
qtd_batata = int(input("Quantas porções de batata frita você quer? "))
qtd_refrigerante = int(input("Quantos refrigerantes você quer?"))
qtd_coxinha = int(input("Quantas coxinhas você quer? "))

#fechando a conta
total_hamburguer = qtd_hamburguer * 39.59
total_batata = qtd_batata * 15.00
total_refrigerante = qtd_refrigerante * 8.59
total_coxinha = qtd_coxinha * 9.90
valor_total = total_hamburguer + total_batata + total_refrigerante + total_coxinha

# exibindo o cupom fiscal
print("\n" "=" * 30)
print(" " * 8 + "CUPOM FISCAL" + " " * 8)
print("=" * 30)
print(f"Cliente: {nome_cliente}")
print(f"Total X-tudão: {total_hamburguer}")
print(f"Total Batata frita: {total_batata}")
print(f"Total Refrigerantes:{total_refrigerante}")
print(f"Total Coxinhas: {total_coxinha}")

print(f"Total do pedido: {valor_total}")


