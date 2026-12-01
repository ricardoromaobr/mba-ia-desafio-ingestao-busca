# Desafio MBA Engenharia de Software com IA - Full Cycle

### Para executar a aplicação siga os passos: 
No diretório onde o projeto foi clonado siga as instruções
1. Subir o banco de dados
```shell
docker compose up -d 
```

2. Prepare o ambiente python
```shell
pthon3 -m venv venv 
source venv/bin/activate 
````
- Faça uma copia do arquivo de ambiente `.env.example` para `.env`
- No arquivo `.env` Defina as variáveis de ambiente

```
GOOGLE_API_KEY=<sua api key do google gemini>
GOOGLE_EMBEDDING_MODEL='models/embedding-001'
OPENAI_API_KEY=<sua api key do chatgpt>
OPENAI_EMBEDDING_MODEL='text-embedding-3-small'
DATABASE_URL= <url de conexão do banco de dados>
PG_VECTOR_COLLECTION_NAME=<collection name>
PDF_PATH=<path para o pdf. ex: './document.pdf'>
```


Exemplo de URL postgres rodando localhost, instalação na própria máquina

```
postgresql+psycopg://postgres:postgres@localhost:5432/rag
```

Esses variáveis são fundamental para que a palicação funcione.


3. Fazer a carga do arquivo `document.pdf` para o banco de dados `rag`. No diretório onde você clonou o projeto faça:

```shell 
python3 src/ingest.py
````
4. Feito isso você pronto para interagir com o banco de dados fazendo as perguntas rodando o chat: 
```shell
python3 src/chat.py
``` 

Você deve visualizar uma tela como essa:   
![](./assets/screenshot-1.png)

Interaja com o chat

![](./assets/screenshot2.png)

