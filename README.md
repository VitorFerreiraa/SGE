# 📅 SGE - Sistema de Gestão de Eventos

O **SGE** é uma aplicação web completa desenvolvida em **Django (Python)** para o gerenciamento de eventos acadêmicos e corporativos.
O sistema controla todo o fluxo do evento: desde o cadastro de participantes e inscrição em atividades específicas, até o credenciamento via QR Code e a emissão automática de certificados em PDF.

---

## 🚀 Funcionalidades Principais

### 👤 Área do Participante
* **Cadastro e Login:** Sistema de autenticação seguro.
* **Catálogo de Eventos:** Visualização de eventos disponíveis e suas atividades (sub-eventos).
* **Inscrição Inteligente:**
    * Validação de conflito de horários (impede inscrição em palestras simultâneas).
    * Feedback visual imediato de atividades já inscritas.
* **Painel "Minhas Inscrições":**
    * Status da inscrição (Pendente/Confirmada).
    * **Bilhete Digital:** Visualização de QR Code único para entrada.
    * **Certificado:** Download do certificado em PDF (após liberação).

### 🛡️ Painel de Gestão (Administrador)
* **Dashboard Visual:**
    * KPIs (Total de Eventos e Usuários).
    * Gráfico interativo (Chart.js) mostrando a adesão por palestra/atividade.
* **Gestão de Conteúdo (CRUD):**
    * Criação e edição de Eventos e Sub-eventos.
    * Gerenciamento de Usuários e Permissões.
* **Controle de Certificados:**
    * Cadastro de modelos de certificado (upload de imagem de fundo).
    * Liberação de certificados individualmente ou **em massa** para todos os participantes.
* **Sistema de Check-in:**
    * Scanner de QR Code integrado à câmera do dispositivo.
    * Validação em tempo real da presença do participante.
* **Relatórios:**
    * Listas de presença para impressão.
    * Relatórios de inscritos por evento.

---

## 🛠️ Tecnologias Utilizadas

* **Back-end:** Python 3.12+, Django 5.x
* **Front-end:** HTML5, CSS3 (Estilização Customizada), JavaScript
* **Banco de Dados:** SQLite (Padrão) / Configurável para PostgreSQL
* **Bibliotecas Principais:**
    * `WeasyPrint`: Geração de Certificados em PDF.
    * `Pillow`: Manipulação de imagens.
    * `qrcode`: Geração dos códigos QR.
    * `Chart.js`: Gráficos dinâmicos no dashboard.
    * `html5-qrcode`: Leitor de QR Code via câmera.

---

## ⚙️ Instalação e Configuração

Siga os passos abaixo para rodar o projeto localmente.

# 1. Pré-requisitos
* Python instalado.
* **Importante (Windows):** Para gerar PDFs, é necessário instalar o **GTK3 Runtime**.
    * [Download do GTK3 Installer](https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases)
    * Após instalar, adicione a pasta `bin` do GTK ao `PATH` do Windows.

# 2. Clonar e Configurar
bash
### Clone o repositório
`git clone [https://github.com/seu-usuario/seu-projeto.git](https://github.com/seu-usuario/seu-projeto.git)`

### Entre na pasta
`cd my_event`

### Crie um ambiente virtual
`python -m venv venv`

### Ative o ambiente virtual
#### Windows:
`venv\Scripts\activate`
#### Linux/Mac:
`source venv/bin/activate`

#### Instale as dependências
`pip install django weasyprint qrcode pillow`

# 3. Configurar o Banco de Dados
### Crie as migrações iniciais
`python manage.py makemigrations`

### Aplique as migrações
`python manage.py migrate`

# 4. Criar um Administrador
  * Para acessar o Painel de Gestão, você precisa de um superusuário.
    
`python manage.py createsuperuser`

### 5. Executar o Projeto
`python manage.py runserver`

Acesse no navegador: http://127.0.0.1:8000/

# 📖 Como Usar
### Fluxo do Administrador
* Faça login com a conta de superusuário.
* No menu superior, clique em "Painel de Gestão".
* Cadastre um Modelo de Certificado (via Admin do Django /admin).
* Crie um Evento e seus Sub-eventos no Painel de Gestão.
* No dia do evento, use a opção "Check-in" para ler os QR Codes dos alunos.
* Após o evento, use a opção "Liberar Certificados" para gerar os PDFs.
---
# Fluxo do Participante
* Cadastre-se na página inicial.
* Escolha um evento e selecione as palestras desejadas.
* Vá em "Minhas Inscrições" para ver seu QR Code.
* Após participar, o status mudará para "Presença Confirmada".
* Quando o admin liberar, o botão "Baixar Certificado" ficará disponível.
---
# 📄 Licença
Este projeto foi desenvolvido para fins educacionais e de portfólio. Sinta-se à vontade para contribuir ou utilizar como base para seus projetos.
. 
Desenvolvido com 💙 por [João Vitor Ferreira Cavalcante]
