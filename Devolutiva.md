
# Devolutiva formativa — Atividade 02 da SA (revisada)

**Estudante:** Heliton Demarchi Vila  
**Turma:** São Bento do Sul — Manhã  
**Unidade Curricular:** Programação de Aplicativos  
**Projeto:** Sistema Hospitalar (Flask + SQLite)  
**Repositório:** https://github.com/helitondemarchi2010-cmyk/SA_Heliton  
**Referência consultada:** commit `021e79be6d03ddfec8fc1e6ac96105286d24f9d8`, de 23/11/2026  
**Arquivos analisados:** `codigo/app.py`, `codigo/index.html`, `codigo/static/style.css` e estrutura do repositório.  
**Escopo:** Atividade 02 — interface funcional, organização e documentação; não equivale a nota oficial.

## Evolução desde a última avaliação

Heliton, na consulta anterior o repositório possuía apenas a estrutura inicial. Agora há código Python, uma interface HTML com formulários e uma folha de estilos. Essa é uma evolução significativa e permite realizar uma avaliação técnica da sua entrega.

## O que você já conseguiu desenvolver

- Criou uma aplicação Flask com rotas para cadastrar pacientes e médicos, agendar consultas, registrar diagnósticos e excluir consultas.
- Implementou a criação das tabelas `pacientes`, `medicos` e `consultas` no SQLite, com consultas que reúnem os dados por meio de `JOIN`.
- Usou formulários HTML com `method='post'` para enviar dados às rotas da aplicação.
- Empregou `render_template_string()` e estruturas Jinja para apresentar pacientes, médicos e consultas na página.
- Separou uma folha de estilos em `codigo/static/style.css` e a vinculou corretamente ao HTML usado pelo Flask.
- Aplicou consultas SQL parametrizadas (`?`), reduzindo riscos associados à concatenação de entradas do usuário.
- Tratou a duplicação de CPF pelo índice `UNIQUE` do banco e apresentou mensagem ao usuário.

## O que precisa ser corrigido

### 1. Remover código Python de dentro de `codigo/index.html`

O arquivo `codigo/index.html` termina com instruções Python, como `@app.route(...)`, após o fechamento de `</html>`. Isso não pertence a um documento HTML e parece ser uma cópia parcial do backend.

**Como melhorar:** deixar somente HTML nesse arquivo. Preferencialmente, mover a página para `codigo/templates/index.html`, alterar o Python para usar `render_template('index.html', ...)` e manter as rotas exclusivamente em `codigo/app.py`.

### 2. Eliminar duplicidade entre a interface e o backend

O HTML realmente utilizado pela aplicação está armazenado na variável `HTML` dentro de `codigo/app.py`. Por isso, mudanças feitas em `codigo/index.html` não serão refletidas automaticamente na tela gerada pelo Flask.

**Como melhorar:** utilizar um único arquivo de template, com HTML separado do Python. Manter `codigo/static/style.css` para a estilização. Não é necessário utilizar JavaScript para que formulários Flask funcionem.

### 3. Melhorar a validação de dados

Os formulários usam `required`, mas não verificam adequadamente nome vazio com espaços, formato de CPF fictício, data da consulta nem a existência dos identificadores recebidos.

**Como melhorar:** validar e normalizar os campos no servidor, tratar erros de agendamento e apresentar mensagens claras, sem depender apenas das restrições do navegador.

### 4. Revisar a exclusão de consultas

A rota `/excluir/<id>` remove registros por uma requisição GET disparada por um link. Essa abordagem não é recomendada para operações que alteram dados.

**Como melhorar:** usar um formulário com `method='post'` para excluir, exibir confirmação ao usuário e, em uma evolução futura, acrescentar proteção contra CSRF.

### 5. Documentar a execução e o caráter didático

O README ainda é predominantemente o modelo inicial da SA. Além disso, `app.run(debug=True)` deve ser restrito ao desenvolvimento.

**Como melhorar:** registrar os comandos `pip install flask` e `python codigo/app.py` (quando executado na raiz), informar a URL local, descrever as operações e indicar que o sistema hospitalar deve utilizar somente dados fictícios. O modo de depuração não deve ser usado em publicação real.

## Oportunidades de melhoria

- Usar caminhos absolutos baseados em `Path(__file__)` para que `hospital.db` seja criado sempre no local esperado, independentemente do diretório de execução.
- Considerar `PRAGMA foreign_keys = ON` para que o SQLite verifique relações entre pacientes, médicos e consultas.
- Criar funções auxiliares para validar dados e reduzir o código dentro das rotas.
- Ajustar a apresentação das datas e incluir avisos quando não houver pacientes ou médicos cadastrados para agendar uma consulta.
- Acrescentar testes automatizados para cadastros duplicados, registros inválidos e operações de agendamento.

## Testes recomendados

1. Iniciar o Flask a partir de uma cópia limpa do repositório e abrir a página principal.
2. Cadastrar paciente fictício e tentar cadastrar novamente o mesmo CPF.
3. Cadastrar um médico e agendar uma consulta para os registros existentes.
4. Registrar um diagnóstico e conferir a atualização na tabela.
5. Excluir uma consulta e verificar sua remoção.
6. Tentar agendar uma consulta sem paciente ou médico disponível.
7. Testar entradas vazias, com espaços e datas inválidas.
8. Modificar o template e conferir se a alteração aparece corretamente após separar HTML e Python.

## Prioridades para a próxima versão

1. **Separar o HTML do Python e corrigir o arquivo `codigo/index.html`.**
2. **Manter um único template usado efetivamente pelo Flask.**
3. **Corrigir a exclusão por GET e reforçar a validação dos formulários.**
4. **Atualizar o README com comandos, funcionalidades e limitações.**
5. **Apresentar o fluxo de cadastro, agendamento, atendimento e exclusão funcionando em aula.**

## Mensagem final

Heliton, a nova versão representa progresso concreto. Você aplicou rotas Flask, formulários HTML e operações de banco de dados para resolver um problema coerente com o tema hospitalar. O maior ajuste agora é **organizar a interface em um template único e corrigir o HTML que contém código Python**, além de aprimorar validações e documentação.

---
