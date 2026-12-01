# Laboratório INSS + IBGE

Projeto didático Databricks Free Edition. Pipeline parametrizado por ano, mes, catalogo e modo, com camadas Bronze, Silver e Gold e aplicação Streamlit. A homologação com fontes reais e execução no Databricks ainda é necessária.

Importe o repositório como Git Folder. Execute os notebooks em ordem, configure um Lakeflow Job sequencial com os mesmos parâmetros e limite de uma execução simultânea. Use catálogo workspace (ou outro existente). Configure o app com Job ID e SQL Warehouse HTTP Path, permissões de execução e SELECT na Gold. A URL nativa exige autenticação.

Fontes: https://dadosabertos.inss.gov.br/ e https://sidra.ibge.gov.br/tabela/6579. Não publique dados brutos ou credenciais.


## Laboratório — execução
1. No Databricks Free, crie Git Folder com https://github.com/EasyBigDataBR/inss-ibge.git, branch main.
2. Selecione compute serverless e inclua requests e openpyxl nas dependências dos notebooks. Use catálogo workspace ou mba se existente.
3. Configure widgets ano=2025, mes=08, catalogo=workspace, modo=online. Execute notebooks 00 a 07 em ordem. Confirme cabeçalhos e granularidade do INSS antes de automatizar.
4. Se rede bloqueada, execute localmente pip install requests e python scripts/baixar_fontes.py 202508 (repita 202509). Faça upload de data/raw para /Volumes/workspace/inss/fontes e use modo=offline. Se CKAN falhar, baixe o arquivo oficial manualmente e renomeie inss_AAAAMM.xlsx ou .csv; obtenha JSONs IBGE pelos endpoints do notebook 02.
5. Crie JOB_INSS_IBGE com oito tarefas sequenciais, parâmetros ano, mes, catalogo, modo e máximo de uma execução simultânea. Teste dois meses disponíveis e reprocessamento.
6. Inicie SQL Warehouse, consulte workspace.inss.gold_inss_ibge e copie HTTP Path.
7. Crie Databricks App Streamlit, configure app/app.yaml com Job ID, HTTP Path, catálogo e modo. Conceda Can Manage Run no Job, Can Use no warehouse, USE CATALOG, USE SCHEMA e SELECT na Gold à identidade do app. Execute primeiro um mês para criar Gold. Faça deploy da pasta app e compartilhe URL autenticada.
8. Entregue URL, evidências dos Jobs, auditoria, dois CSVs, diagrama, dicionário e interpretação dos rankings absoluto e proporcional. Não inclua credenciais ou microdados.
 
Fontes: https://dadosabertos.inss.gov.br/dataset/beneficios-concedidos-plano-de-dados-abertos-jun-2023-a-jun-2025 ; https://sidra.ibge.gov.br/tabela/6579 ; https://servicodados.ibge.gov.br/api/docs/localidades .
 
Limitações: implementação de referência não homologada no Databricks; confirmar disponibilidade das fontes e layout real. Concessões não equivalem a pessoas distintas nem despesa. População anual. Acesso anônimo exige hospedagem externa protegida, não implementada.
