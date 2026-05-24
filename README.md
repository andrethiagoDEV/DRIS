PROJETO: Sistema Inteligente para Detecção de Retinopatia

====================================================
ESTRUTURA DO PROJETO
====================================================

app.py
-----------------------------------------
Arquivo principal do sistema.

Funções:

✓ Inicializa Flask
✓ Registra rotas
✓ Conecta banco
✓ Carrega configurações
✓ Inicia aplicação

Exemplo:

app.run()



config.py
-----------------------------------------

Centraliza configurações.

Exemplos:

✓ Banco de dados
✓ Secret key
✓ Uploads
✓ Emails
✓ Caminhos dos modelos



requirements.txt
-----------------------------------------

Bibliotecas do projeto.

Exemplo:

Flask
Torch
OpenCV
SQLAlchemy



====================================================
DATABASE
====================================================

database.py
-----------------------------------------

Cria conexão com banco.

Exemplo:

db=SQLAlchemy()



models.py
-----------------------------------------

Define tabelas do banco.

Exemplo:

Paciente
Exame
Usuário
Médico



migrations/
-----------------------------------------

Guarda histórico de alterações
do banco.

Exemplo:

Adicionar coluna email
Criar tabela exames



====================================================
AUTH
====================================================

routes.py
-----------------------------------------

Rotas de login.

Exemplos:

/login

/logout

/recuperar-senha



decorators.py
-----------------------------------------

Controla permissões.

Exemplos:

Administrador acessa:

/admin

Médico acessa:

/medico



====================================================
ADMIN
====================================================

routes.py
-----------------------------------------

Rotas da área administrativa.

Funções:

✓ Cadastrar médico
✓ Cadastrar paciente
✓ Editar paciente
✓ Consultar paciente



====================================================
MEDICO
====================================================

routes.py
-----------------------------------------

Rotas da área médica.

Funções:

✓ Buscar paciente
✓ Upload exame
✓ Ver resultados
✓ Salvar observações



====================================================
PACIENTE
====================================================

routes.py
-----------------------------------------

Rotas do paciente.

Funções:

✓ Consultar exame
✓ Baixar PDF
✓ Ver histórico



====================================================
IA
====================================================

inference_api.py
-----------------------------------------

Realiza classificação da retina.

Funções:

✓ Carrega modelos
✓ Faz predição
✓ Retorna resultado



ensemble.py
-----------------------------------------

Combina os 4 modelos.

Funções:

✓ EfficientNet
✓ DenseNet
✓ ConvNeXt
✓ Swin



gradcam.py
-----------------------------------------

Gera mapa de calor.

Funções:

✓ Detecta regiões importantes
✓ Cria imagem explicativa



preprocess.py
-----------------------------------------

Prepara imagem.

Funções:

✓ Resize
✓ Normalize
✓ Transformações



models/
-----------------------------------------

Armazena modelos treinados.

Arquivos:

best_efficientnet_b3.pth

best_densenet121.pth

best_convnext_tiny.pth

best_swin_tiny.pth



====================================================
STATIC
====================================================

css/
-----------------------------------------

Arquivos CSS do sistema.

base.css
→ estilo global

components.css
→ botões, cards etc

admin.css
→ páginas ADM

medico.css
→ páginas Médico

paciente.css
→ páginas Paciente



js/
-----------------------------------------

Scripts JavaScript.

Funções:

✓ Upload
✓ AJAX
✓ Interações



img/
-----------------------------------------

Imagens do sistema.

Logo
Ícones
Backgrounds



====================================================
TEMPLATES
====================================================

base.html
-----------------------------------------

Template principal.

Todas páginas herdam dele.



admin/
-----------------------------------------

Páginas do administrador.



medico/
-----------------------------------------

Páginas do médico.



paciente/
-----------------------------------------

Páginas do paciente



====================================================
UTILS
====================================================

email_sender.py
-----------------------------------------

Envia emails.

Exemplo:

Link do paciente



pdf_generator.py
-----------------------------------------

Gera PDFs.



token_generator.py
-----------------------------------------

Cria tokens temporários.