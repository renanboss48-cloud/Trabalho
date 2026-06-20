# Resumo

## Tratamento de erros (Bônus)

O projeto possui tratamento básico para:

- Falha de conexão com o Supabase.
- Erros de autenticação da Z-API.
- Respostas inválidas da API.

Script em Python que lê contatos de uma tabela no Supabase e envia uma 
mensagem personalizada via WhatsApp usando a Z-API.

## Tecnologias (segundo as instruções)
- Python 3.10+
- Supabase (banco de dados + API)
- Z-API (envio de WhatsApp)

## Setup da tabela no Supabase

1. Criei um projeto gratuito em supabase.com
2. No Table Editor, criei uma tabela chamada `contatos` com as colunas:
   - `id` (int8, chave primária, automático)
   - `nome` (text)
   - `telefone` (text) — formato: 55DDDNUMERO, ex: 5571999998888
3. Observação: o RLS foi desativado para permitir o acesso utilizando a chave configurada no projeto.

## Fluxo

1. Conecta ao Supabase.
2. Busca até 3 contatos da tabela `contatos`.
3. Personaliza a mensagem utilizando o campo `nome`.
4. Envia a mensagem via Z-API para o número cadastrado.
5. Exibe logs de sucesso ou erro.

## Variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto com:

\```
SUPABASE_URL=sua_url_do_projeto
SUPABASE_KEY=sua_anon_key
ZAPI_INSTANCE_ID=seu_instance_id
ZAPI_TOKEN=seu_token
\```

# Criar e ativar ambiente virtual (utilizando o cmd)
python -m venv venv
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt

# Rodar
python main.py
\```

## Exemplo de mensagem (Após a conclusão do código)

Olá, João tudo bem com você?

