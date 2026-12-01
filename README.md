# Laboratório INSS + IBGE

Projeto didático Databricks Free Edition. Pipeline parametrizado por ano, mes, catalogo e modo, com camadas Bronze, Silver e Gold e aplicação Streamlit. A homologação com fontes reais e execução no Databricks ainda é necessária.

Importe o repositório como Git Folder. Execute os notebooks em ordem, configure um Lakeflow Job sequencial com os mesmos parâmetros e limite de uma execução simultânea. Use catálogo workspace (ou outro existente). Configure o app com Job ID e SQL Warehouse HTTP Path, permissões de execução e SELECT na Gold. A URL nativa exige autenticação.

Fontes: https://dadosabertos.inss.gov.br/ e https://sidra.ibge.gov.br/tabela/6579. Não publique dados brutos ou credenciais.
