QuackInstallerMixer

QuackInstallerMixer é uma ferramenta para Windows que permite criar instaladores customizados e únicos para múltiplos softwares .exe, inspirada no conceito do Ninite, mas totalmente voltada para uso local.

Ela permite que administradores de TI ou usuários avançados criam um único instalador que executa múltiplos programas de forma sequencial, com controle da ordem de instalação, execução silenciosa sempre que possível e histórico detalhado de cada instalação.

Funcionalidades principais

Seleção de softwares: adicione qualquer instalador .exe ou .msi e configure parâmetros de instalação silenciosa.

Ordem de instalação: arraste os softwares na lista para definir a sequência de instalação.

Gerador de instalador único: cria um .exe final que contém todos os softwares selecionados.

Execução sequencial: cada instalador é executado um a um, aguardando a conclusão antes de iniciar o próximo.

Histórico de execução: indica se cada instalação foi sucesso, falha ou cancelada, mesmo se algum instalador for fechado manualmente.

Barra de progresso: mostra o andamento geral do processo de geração do instalador e execução dos softwares.

Customização do nome final: escolha o nome do instalador final, ideal para distribuir internamente.

Tecnologias utilizadas

Python 3.10+

PyQt6: interface gráfica moderna e intuitiva

PyInstaller: geração de executável único

Subprocess: execução sequencial de instaladores

Exemplo de uso

Abra o QuackInstallerMixer.

Adicione softwares como Office, Chrome, AnyDesk, Adobe Reader, FortiClient VPN, etc.

Defina a ordem de instalação arrastando os itens na lista.

Clique em "Gerar Instalador" e escolha o nome do arquivo final.

Execute o instalador gerado em qualquer máquina Windows 10 ou 11 para instalar automaticamente todos os programas selecionados.

Diferenciais

Totalmente offline: não depende de internet para gerar o instalador.

Registro visual detalhado do progresso de cada software.

Mantém a instalação em caso de falha ou cancelamento de um software.

Fácil de usar para equipes de TI sem necessidade de scripts adicionais.

Estrutura do projeto
QuackInstallerMixer/
├── main.py              # Aplicação principal (GUI)
├── software_item.py     # Classe que representa cada software
├── installer_builder.py # Funções de build do instalador final
├── README.md            # Este arquivo
└── requirements.txt     # Dependências Python

Instalação

Clone o repositório:

git clone https://github.com/seuusuario/QuackInstallerMixer.git


Crie e ative um ambiente virtual (opcional, mas recomendado):

python -m venv .venv
source .venv/Scripts/activate  # Windows


Instale as dependências:

pip install -r requirements.txt


Execute o aplicativo:

python main.py

Contribuição

Contribuições são bem-vindas! Você pode:

Abrir issues para bugs ou sugestões de melhorias

Submeter pull requests com novas funcionalidades

Licença

MIT License – veja o arquivo LICENSE
 para mais informações.
