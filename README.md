# API de catálogo de Carros

## 1. Descrição do Domínio
Esta API foi desenvolvida como caso de estudo. O projeto foca no relacionamento entre dois recursos principais:
* **Usuários (`Users`)**: Entidades que representam os vendedores e clientes do sistema.
* **Carros (`Cars`)**: Veículos cadastrados que possuem um vínculo direto com um usuário proprietário (`owner_id`).

A aplicação permite o controle completo do inventário (CRUD) e garante que operações sensíveis (como criar ou deletar carros) sejam realizadas apenas por usuários autenticados e autorizados.

## 2. Pilha Tecnológica e Contextualização
Atendendo aos requisitos de pesquisa e tendências de mercado discutidas em aula:
* **Linguagem**: Python 3.14 (Utilizando tipagem estática para maior segurança).
* **Framework**: **FastAPI** — Escolhido em substituição ao Node.js/Express.js por oferecer validação nativa e geração automática de documentação.
* **ORM**: **SQLAlchemy** — Utilizado para mapear os objetos Python diretamente para o banco de dados, facilitando a manutenção.
* **Banco de Dados**: **SQLite** — Utilizado para persistência real de dados em arquivo local.
* **Autenticação**: **JWT (JSON Web Token)** — Implementado para garantir uma comunicação *stateless*, onde a identidade do usuário é validada via token em cada requisição protegida.

## 3. Arquitetura do Projeto
O projeto respeita rigorosamente a **separação de responsabilidades em camadas**, seguindo o padrão Router-Controller-Service-Repository:



* **Routers**: Definição de endpoints e métodos HTTP.
* **Controllers**: Orquestração dos dados de entrada e saída.
* **Services**: Camada onde residem as regras de negócio e validações de segurança.
* **Repositories (DAO)**: Abstração da persistência que interage diretamente com o banco de dados.
* **Models/Schemas**: Definição das tabelas do banco e contratos de dados (Pydantic).

## 4. Instruções de Instalação e Execução Local
Siga os passos abaixo para rodar a aplicação em seu ambiente local (testado em Arch Linux):

1.  **Clonar o repositório**:
    ```bash
    git clone https://github.com/FelipeFontanaSeganfredo/trab_1_servicos_web.git
    cd TRAB_1
    ```
2.  **Configurar o ambiente virtual**:
    ```bash
    python -m venv venv
    source venv/bin/activate
    ```
3.  **Instalar dependências**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Executar a API**:
    ```bash
    uvicorn main:app --reload
    ```
    A API estará disponível em `http://localhost:8000`.

## 5. Tabela de Rotas da API
| Recurso | Método | Rota | Descrição | Status (Sucesso/Erro) | Autenticação |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Auth** | POST | `/auth/login` | Login e geração de Token JWT | 200 / 401 | Livre |
| **Users** | POST | `/users/` | Cadastro de novo usuário | 200 / 400 | Livre |
| **Users** | GET | `/users/` | Listagem de todos os usuários | 200 | Livre |
| **Users** | DELETE | `/users/{id}` | Remoção do próprio perfil | 200 / 403 / 404 | **JWT** |
| **Cars** | POST | `/cars/` | Cadastro de carro (vínculo automático) | 200 / 401 | **JWT** |
| **Cars** | GET | `/cars/` | Listagem de todos os veículos | 200 | Livre |
| **Cars** | PUT | `/cars/{id}` | Atualização de dados do veículo | 200 / 404 | **JWT** |
| **Cars** | DELETE | `/cars/{id}` | Exclusão de um veículo | 200 / 404 | **JWT** |

## 6. Documentação e Validação
* **OpenAPI (Swagger)**: A documentação completa e testável pode ser acessada em `http://localhost:8000/docs`.
* **Ferramentas Externas**: Foram realizados testes via **Insomnia**. A collection exportada encontra-se na pasta `/collection`.
* **Testes Automatizados (Bônus)**: O projeto inclui uma suíte de testes desenvolvida com **Pytest**, garantindo a integridade dos fluxos de autenticação e relacionamento.

---
### Pasta de Evidências
Consulte a pasta `./evidencias` no repositório para visualizar as capturas de tela das rotas em funcionamento e o relatório de execução dos testes.