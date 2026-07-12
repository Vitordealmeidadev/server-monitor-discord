# Server Monitor with Discord Alerts 🚀

Este é um script automatizado em Python desenvolvido para monitorar a disponibilidade de servidores ou ativos de rede cruciais. Utilizando comandos nativos de rede, o script verifica se o destino está online e, caso detecte alguma instabilidade ou queda, dispara um alerta em tempo real em um canal do Discord através de Webhooks.

---

## 🛠️ Tecnologias e Conceitos Aplicados

* **Python 3**: Utilização de bibliotecas nativas para automação e o pacote `requests` para comunicação HTTP.
* **Cross-Platform**: Código inteligente que identifica automaticamente o sistema operacional (Windows ou Linux) para executar os comandos corretos de `ping`.
* **Segurança (DevOps Best Practices)**: Uso estrito de variáveis de ambiente (`os.getenv`) para consumir a URL do Webhook, garantindo que credenciais sensíveis nunca fiquem expostas no código-fonte (Hardcoded).

---

## 📦 Pré-requisitos

Antes de rodar o script, certifique-se de ter o Python 3 instalado e instale a biblioteca de requisições HTTP executando o comando abaixo no terminal:

```bash
pip install requests
