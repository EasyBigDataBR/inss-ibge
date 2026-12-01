# Laboratório local Jupyter

1. Clone o repositório ou faça pull.
2. Entre em `jupyter_api`.
3. Execute `python -m pip install -r requirements.txt`.
4. Execute `python -m jupyterlab`.
5. Abra `01_CONSUMO_API_INSS_IBGE.ipynb` e execute célula por célula.
6. Configure ano e mês. O download INSS exige revisão e ativação explícita; se houver HTTP 403, baixe manualmente pelo portal oficial.
7. Envie os arquivos de `data/raw` ao Volume `/Volumes/workspace/inss/fontes/` quando for realizar a atividade incremental.

Não execute o Job antes da fase ANTES do notebook 09. Este laboratório não altera o Job nem acessa o Databricks. APIs não homologadas nesta publicação.
