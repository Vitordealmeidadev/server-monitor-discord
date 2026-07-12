import os
import requests
import platform

# Configuração do alvo (Pode ser um IP ou um site como 'google.com')
TARGET_HOST = "8.8.8.8" 

# A URL do Webhook do Discord (Vem por variável de ambiente por segurança)
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")

def check_server(host):
    """Verifica se o servidor está online adaptado para Windows ou Linux."""
    # Descobre se o seu PC é Windows ou Linux/Mac para usar o comando de ping certo
    param = "-n" if platform.system().lower() == "windows" else "-c"
    
    # Executa o ping silenciosamente
    response = os.system(f"ping {param} 1 {host} > {'nul' if platform.system().lower() == 'windows' else '/dev/null'} 2>&1")
    return response == 0

def send_discord_alert(message):
    """Envia o alerta direto para o canal do Discord."""
    if not DISCORD_WEBHOOK_URL:
        print("Erro: A variável DISCORD_WEBHOOK_URL não foi configurada.")
        return

    payload = {
        "content": message
    }

    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=payload)
        if response.status_code == 204: # Discord retorna 204 quando dá certo
            print("Alerta enviado com sucesso para o Discord!")
        else:
            print(f"Falha ao enviar. Status: {response.status_code}")
    except Exception as e:
        print(f"Erro ao conectar com o Discord: {e}")

def main():
    print(f"Checando status do servidor {TARGET_HOST}...")
    
    if not check_server(TARGET_HOST):
        print("Servidor fora do ar! Enviando alerta...")
        alerta = f"🚨 **ALERTA DE INFRAESTRUTURA** 🚨\nO servidor `{TARGET_HOST}` está inacessível! Verifique o quanto antes."
        send_discord_alert(alerta)
    else:
        print("Servidor operando normalmente.")

if __name__ == "__main__":
    main()