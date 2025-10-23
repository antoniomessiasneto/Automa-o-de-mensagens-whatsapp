import pandas as pd
import time
import urllib
import os # Adicionado para lidar com caminhos de forma mais robusta

# --- MÓDULOS SELENIUM ESSENCIAIS ---
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

# Módulos para estabilidade e tratamento de erros de tempo
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException 

# --- CONFIGURAÇÃO INICIAL DO NAVEGADOR (CHROME com Sessão Persistente) ---

# 1. Defina o caminho COMPLETO para o executável chrome.exe.
CHROME_PATH = "C:/Program Files/Google/Chrome/Application/chrome.exe"

# 2. Caminho para salvar a sessão do WhatsApp Web.
# O script criará esta pasta se ela não existir.
# ATENÇÃO: Use 'os.path.join' para garantir que o caminho funcione
base_dir = os.path.dirname(os.path.abspath(__file__))
PROFILE_PATH = os.path.join(base_dir, "whatsapp_perfil")

try:
    chrome_options = ChromeOptions()
    chrome_options.binary_location = CHROME_PATH
    
    # Adiciona o perfil de usuário para manter o login
    chrome_options.add_argument(f"user-data-dir={PROFILE_PATH}") 
    
    # Inicializa o serviço e baixa o driver (se necessário)
    service = ChromeService(ChromeDriverManager().install())
    
    # Inicia o WebDriver
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
except Exception as e:
    print("\nERRO CRÍTICO ao iniciar o navegador. Verifique o caminho do Chrome e sua conexão.")
    print(f"Detalhe do erro: {e}")
    exit()


# 3. Leitura da Lista de Contatos
try:
    df = pd.read_excel("contatos.xlsx")
    total_contatos = len(df)
    print("Lista de contatos carregada com sucesso.")
except FileNotFoundError:
    print("ERRO: Arquivo 'contatos.xlsx' não encontrado na pasta.")
    print("Crie um arquivo com colunas 'Nome', 'Telefone', 'Mensagem'.")
    driver.quit()
    exit()
except Exception:
    print("ERRO: Falha ao ler 'contatos.xlsx'. Verifique o arquivo e se 'openpyxl' está instalado.")
    driver.quit()
    exit()


# 4. Abrir o WhatsApp Web e aguardar o login (ESPERA OTIMIZADA)
driver.get("https://web.whatsapp.com/")
print("\n****************************************************")
print("AGUARDANDO CONEXÃO ESTÁVEL DO WHATSAPP WEB...")
print("****************************************************\n")

# Tempo de espera otimizado: espera até que a tela principal carregue.
try:
    wait_login = WebDriverWait(driver, 30) 
    # Espera pelo campo de busca (indica que o login/carregamento foi concluído)
    search_input_xpath = '//*[@data-testid="search"]' 
    wait_login.until(
        EC.presence_of_element_located((By.XPATH, search_input_xpath))
    )
    print("CONEXÃO ESTABELECIDA. Iniciando envio...")
    
except TimeoutException:
    print("AVISO: O WhatsApp Web demorou mais de 30s para carregar a tela principal.")
    print("Verifique a conexão do seu celular. Prosseguindo...")


# 5. Loop de Envio das Mensagens
for index, linha in df.iterrows():
    nome = linha['Nome']
    telefone = str(linha['Telefone']).replace(' ', '').replace('-', '')
    mensagem = linha['Mensagem']
    
    texto_codificado = urllib.parse.quote(mensagem)
    link_whatsapp = f"https://web.whatsapp.com/send?phone={telefone}&text={texto_codificado}"
    
    print(f"[{index + 1}/{total_contatos}] Tentando enviar para: {nome} ({telefone})")
    
    try:
        # Navega para o chat
        driver.get(link_whatsapp)
        
        # --- LÓGICA DE ESPERA EXPLÍCITA (20s) + CLIQUE FORÇADO ---
        
        # O seletor que funcionou para você anteriormente (o mais estável)
        btn_enviar_xpath = '//*[@aria-label="Enviar"]' 
        
        wait = WebDriverWait(driver, 20) # 20 segundos de espera por contato
        
        # 1. Espera o botão de envio ficar CLICÁVEL 
        botao_enviar = wait.until(
            EC.element_to_be_clickable((By.XPATH, btn_enviar_xpath)) 
        )
        
        # 2. Pequena pausa de segurança
        time.sleep(1) 
        
        # 3. CLIQUE FORÇADO VIA JAVASCRIPT
        driver.execute_script("arguments[0].click();", botao_enviar)
        
        print(f"   -> Mensagem enviada para {nome} com sucesso (via JS)!")
        
        # Pausa entre envios (recomendado)
        time.sleep(5) 

    except TimeoutException:
        # Se falhar aqui, o botão não apareceu em 20s (problema de número/conexão)
        print(f"   -> TIMEOUT/ERRO: O botão de envio NÃO APARECEU após 20s para {nome}.")
        print("   -> Verifique a validade do número ou a conexão do WhatsApp Web.")
        time.sleep(5)
        continue
        
    except Exception as e:
        # Captura outros erros, incluindo NoSuchElementException que é a sua falha atual
        print(f"   -> ERRO (Geral): Falha ao encontrar/enviar para {nome}. Detalhe: {e}")
        time.sleep(5)
        continue

# 6. Finalização
driver.quit()
print("\n====================================================")
print("Automação de envio concluída. O navegador foi fechado.")
print("====================================================")
