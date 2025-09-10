import string
import secrets

def gerar_senha(tamanho=12, usar_maiusculas=True, usar_minusculas=True,
                usar_digitos=True, usar_simbolos=True):
    caracteres = ""
    if usar_maiusculas:
        caracteres += string.ascii_uppercase
    if usar_minusculas:
        caracteres += string.ascii_lowercase
    if usar_digitos:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += string.punctuation

    if not caracteres:
        raise ValueError("Nenhum conjunto de caracteres selecionado!")

    return ''.join(secrets.choice(caracteres) for _ in range(tamanho))


if __name__ == "__main__":
    print("GERADOR DE SENHAS")

    try:
        tamanho = int(input("Digite o tamanho da senha: "))

        usar_maiusculas = input("Incluir letras MAIÚSCULAS? (s/n): ").lower() == "s"
        usar_minusculas = input("Incluir letras minúsculas? (s/n): ").lower() == "s"
        usar_digitos = input("Incluir números? (s/n): ").lower() == "s"
        usar_simbolos = input("Incluir símbolos (!@#$%)? (s/n): ").lower() == "s"

        quantidade = int(input("Quantas senhas deseja gerar?: "))

        senhas = [gerar_senha(tamanho, usar_maiusculas, usar_minusculas, usar_digitos, usar_simbolos) for _ in range(quantidade)]

        print("\nSENHAS GERADAS:")
        for i, senha in enumerate(senhas, start=1):
            print(f"{i}: {senha}")

        salvar = input("\nDeseja salvar as senhas em um arquivo .txt? (s/n): ").lower()
        if salvar == "s":
            nome_arquivo = input("Digite o nome do arquivo (ex: senhas.txt): ").strip()
            if not nome_arquivo.endswith(".txt"):
                nome_arquivo += ".txt"

            with open(nome_arquivo, "w", encoding="utf-8") as f:
                f.write("SENHAS GERADAS:\n")
                for i, senha in enumerate(senhas, start=1):
                    f.write(f"{i}: {senha}\n")

            print(f"Senhas salvas no arquivo: {nome_arquivo}")

    except ValueError:
        print("Entrada inválida. Digite apenas números onde solicitado.")
