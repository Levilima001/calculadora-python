def main():
    print("=== Calculadora em Python ===")

    try:
        primeiro = float(input("Digite o primeiro número: ").replace(",", "."))
        segundo = float(input("Digite o segundo número: ").replace(",", "."))
    except ValueError:
        print("Digite um número válido, como 3 ou 2,5.")
        return

    print("\nEscolha uma operação:")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    opcao = input("Digite o número da opção: ").strip()

    if opcao == "1":
        resultado = primeiro + segundo
    elif opcao == "2":
        resultado = primeiro - segundo
    elif opcao == "3":
        resultado = primeiro * segundo
    elif opcao == "4":
        if segundo == 0:
            print("Não dá para dividir por zero.")
            return
        resultado = primeiro / segundo
    else:
        print("Opção inválida. Escolha um número de 1 a 4.")
        return

    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
