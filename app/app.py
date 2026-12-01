import os,time,re
import streamlit as st
from databricks.sdk import WorkspaceClient
from databricks import sql
from datetime import date
st.set_page_config(page_title='INSS + IBGE',layout='wide')
st.title('Observatório Previdenciário')
w=WorkspaceClient(); cat=os.getenv('CATALOGO','workspace'); assert re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*',cat)
def query(c):
    with sql.connect(server_hostname=w.config.host.removeprefix('https://').rstrip('/'),http_path=os.environ['SQL_HTTP_PATH'],credentials_provider=lambda:w.config.authenticate) as conn:
        with conn.cursor() as cur:
            cur.execute(f'SELECT * FROM {cat}.inss.gold_inss_ibge WHERE competencia = ?', [c]); return cur.fetchall_arrow().to_pandas()
busy='run_id' in st.session_state
ano=st.selectbox('Ano',list(range(2024,date.today().year+1)),disabled=busy)
mes=st.selectbox('Mês',list(range(1,13)),disabled=busy)
c=f'{ano}{mes:02d}'
if st.button('Executar análise',disabled=busy or date(ano,mes,1)>date.today()):
    try:
        df=query(c)
        if len(df)==27: st.session_state.update(df=df,periodo=c)
        else:
            run=w.jobs.run_now(job_id=int(os.environ['JOB_ID']),job_parameters={'ano':str(ano),'mes':f'{mes:02d}','catalogo':cat,'modo':os.getenv('MODO','online')})
            st.session_state.update(run_id=run.run_id,periodo=c); st.session_state.pop('df',None); st.rerun()
    except Exception as e: st.error('Falha na consulta ou execução. Verifique configuração e permissões.'); print(e)
if busy:
    run=w.jobs.get_run(run_id=st.session_state.run_id); state=run.state.life_cycle_state.value
    st.info(state)
    if state not in ('TERMINATED','SKIPPED','INTERNAL_ERROR'):
        time.sleep(5); st.rerun()
    st.session_state.pop('run_id',None)
    if run.state.result_state and run.state.result_state.value=='SUCCESS':
        st.session_state.df=query(st.session_state.periodo); st.rerun()
    else: st.error('Pipeline reprovado. Consulte o Job.'); st.stop()
if st.session_state.get('periodo')==c and 'df' in st.session_state:
    df=st.session_state.df
    if len(df)!=27 or df.uf.nunique()!=27: st.error('Resultado incompleto'); st.stop()
    n=int(df.total_beneficios.sum()); pop=int(df.populacao.sum())
    a,b,d=st.columns(3); a.metric('Concessões',n); b.metric('População anual',pop); d.metric('Por mil habitantes',round(n*1000/pop,2))
    st.bar_chart(df.set_index('uf').total_beneficios); st.bar_chart(df.set_index('uf').beneficios_por_mil_habitantes)
    st.dataframe(df); st.download_button('Exportar CSV',df.to_csv(index=False),f'inss_{c}.csv')
