from dotenv import load_dotenv

from search import search_prompt
import os

def main():

    load_dotenv()

    os.system('cls' if os.name == 'nt' else 'clear')
    print("Faça sua pergunta, ou digite 'sair' para sair\n")
    while True:
        message = input("PERGUNTA: ").strip()

        if message.lower() in {"sair", "Sair", "SAIR"}:
            break

        if message:         

            # Pass message to your chat chain here
            llm_response = search_prompt(message)         

        if not llm_response:
            print("Não foi possível iniciar o chat. Verifique os erros de inicialização.")

        print(f"RESPOSTA: {llm_response.content}")

if __name__ == "__main__":
    main()