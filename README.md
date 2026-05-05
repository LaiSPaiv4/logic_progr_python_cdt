# Sistema de Arquivos Jovens 3.0 🚀

Este é um sistema simples de gerenciamento de projetos estudantis desenvolvido em **Python**. Ele utiliza arquivos **JSON** para persistir os dados, permitindo criar, listar e editar informações de forma dinâmica.

## 📋 Funcionalidades

- **Configuração Automática**: Cria a pasta `uploads_projetos/` caso ela não exista.
- **Persistência em JSON**: Cada projeto é salvo como um arquivo individual, garantindo que os dados não se percam ao fechar o programa.
- **Interface Amigável**: Menu interativo via linha de comando (CLI).
- **CRUD Funcional**:
  - **Create**: Adiciona novos alunos e resumos.
  - **Read**: Lista todos os projetos salvos de forma organizada.
  - **Update**: Permite carregar um arquivo existente e modificar seu conteúdo.

## 🛠️ Tecnologias Utilizadas

- **Linguagem**: Python 3.x
- **Módulos Nativos**: 
  - `os`: Para manipulação do sistema de arquivos e diretórios.
  - `json`: Para estruturação e leitura dos dados.

## 📂 Estrutura do Projeto

```text
.
├── uploads_projetos/      # Diretório onde os arquivos JSON são armazenados
├── explicacao_json.py     # Arquivo principal com o código Python
└── README.md              # Documentação do projeto