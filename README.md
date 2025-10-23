# Automação de Envio de Mensagens no WhatsApp

Este é um script Python que usa Selenium para automatizar o envio de mensagens do WhatsApp Web, lendo os contatos e mensagens de uma planilha Excel.

## ⚠️ Aviso de Risco (IMPORTANTE)

A automação de contas pessoais do WhatsApp (Web ou App) viola diretamente os Termos de Serviço da plataforma. O uso deste script pode ser detectado pelo WhatsApp e levar ao **banimento temporário ou permanente da sua conta**.

**Use este script por sua conta e risco.** É altamente recomendável usá-lo com um número de telefone de testes.

## Funcionalidades

* **Leitura de Planilha:** Lê contatos (Nome, Telefone) e mensagens de um arquivo `contatos.xlsx`.
* **Sessão Persistente:** Salva sua sessão de login (QR Code) em uma pasta local (`whatsapp_perfil`) para evitar a necessidade de login a cada execução.
* **Espera Robusta:** Usa `WebDriverWait` para lidar com a lentidão do carregamento do WhatsApp Web.
* **Envio Estável:** Utiliza clique via JavaScript para garantir o envio da mensagem mesmo que o botão esteja visualmente instável.

## Configuração

1.  **Instale as Dependências:**
    Você precisará das seguintes bibliotecas Python. Crie um arquivo `requirements.txt` com o conteúdo abaixo e execute `pip install -r requirements.txt`:

    ```text
    pandas
    selenium
    webdriver-manager
    openpyxl
    ```

2.  **Instale o Google Chrome:** Este script depende que o Google Chrome esteja instalado no PC (no local padrão).

## Como Usar

1.  **Crie a Planilha de Contatos:**
    * Crie um arquivo chamado **`contatos.xlsx`** na mesma pasta do script.
    * As colunas obrigatórias são: `Nome`, `Telefone`, `Mensagem`.
    * **Formato do Telefone:** O número deve incluir o código do país e DDD, sem espaços ou símbolos (Ex: `5511987654321`).

2.  **Crie a Pasta de Perfil (Opcional, mas recomendado):**
    * Na primeira execução, o script criará automaticamente uma pasta chamada **`whatsapp_perfil`** para salvar sua sessão.

3.  **Execute o Script:**
    ```bash
    python enviador.py
    ```

4.  **Primeira Execução (Login):**
    * Na primeira vez que rodar, o Chrome abrirá e pedirá que você escaneie o QR Code do WhatsApp Web.
    * Você terá 30 segundos para escanear. Após o login, o script começará o envio.
    * Nas próximas execuções, ele deve logar automaticamente.

---

### 🔒 Segurança no GitHub

**NUNCA ENVIE SEUS DADOS PESSOAIS PARA O GITHUB!**

* **`contatos.xlsx`**: Este arquivo contém números de telefone privados.
* **`whatsapp_perfil/`**: Esta pasta contém sua sessão de login do WhatsApp. Se alguém tiver acesso a ela, pode acessar sua conta.

**Ao enviar para o GitHub, NÃO inclua** esses dois itens. É recomendado criar um arquivo `.gitignore` para bloqueá-los.
