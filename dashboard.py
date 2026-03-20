import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

st.set_page_config(page_title="RE-LLM Framework — UNIFESP", page_icon="🎓", layout="wide")

EXPERIMENTOS = {
    "PROMISE NFR — Gemini 2.5 Flash":    {"dataset":"PROMISE NFR","modelo":"Gemini 2.5 Flash","contexto":"Desc. curta","n":30,"gabarito":18,"detectados":20,"precision":85.0,"recall":58.6,"f1":69.4,"kappa":0.6186,"vp":17,"fp":3,"fn":1,"amb":10,"inc":8,"conf":2},
    "PROMISE NFR — GPT-4o-mini":          {"dataset":"PROMISE NFR","modelo":"GPT-4o-mini","contexto":"Desc. curta","n":30,"gabarito":18,"detectados":6,"precision":83.3,"recall":17.2,"f1":28.6,"kappa":0.2212,"vp":5,"fp":1,"fn":13,"amb":5,"inc":1,"conf":0},
    "Bomba Insulina — Gemini (curto)":    {"dataset":"Bomba de Insulina","modelo":"Gemini 2.5 Flash","contexto":"Desc. curta","n":26,"gabarito":0,"detectados":26,"precision":0.0,"recall":0.0,"f1":0.0,"kappa":0.0,"vp":0,"fp":26,"fn":0,"amb":1,"inc":24,"conf":0},
    "Bomba Insulina — GPT-4o (curto)":    {"dataset":"Bomba de Insulina","modelo":"GPT-4o-mini","contexto":"Desc. curta","n":26,"gabarito":0,"detectados":0,"precision":0.0,"recall":0.0,"f1":0.0,"kappa":0.0,"vp":0,"fp":0,"fn":0,"amb":0,"inc":0,"conf":0},
    "Bomba Insulina — Gemini (completo)": {"dataset":"Bomba de Insulina","modelo":"Gemini 2.5 Flash","contexto":"Completo Volere","n":26,"gabarito":0,"detectados":27,"precision":0.0,"recall":0.0,"f1":0.0,"kappa":0.0,"vp":0,"fp":27,"fn":0,"amb":6,"inc":21,"conf":0},
    "Bomba Insulina — GPT-4o (completo)": {"dataset":"Bomba de Insulina","modelo":"GPT-4o-mini","contexto":"Completo Volere","n":26,"gabarito":0,"detectados":5,"precision":0.0,"recall":0.0,"f1":0.0,"kappa":0.0,"vp":0,"fp":5,"fn":0,"amb":2,"inc":3,"conf":0},
}

ROADMAP = [
    {"camada":"Base Tecnica","rq":"RQ1/3","status":"Concluida","desc":"Framework Python com Gemini + OpenAI. Modulos de elicitacao, validacao e especificacao operacionais."},
    {"camada":"Camada 1 — Avaliacao Cientifica","rq":"RQ2","status":"Em andamento","desc":"Precision, Recall, F1, Kappa. 4 experimentos realizados. Gabarito especialista pendente."},
    {"camada":"Camada 2 — Comparacao Empirica","rq":"RQ2/3","status":"Em andamento","desc":"Variacoes de prompt engineering. Chain-of-Thought. Few-shot. Mais datasets."},
    {"camada":"Camada 3 — Dados Reais","rq":"RQ4/5","status":"Futura","desc":"Caso industrial real. Rastreabilidade. Gestao de mudancas."},
]


CAMADA2 = {
    "Gemini — Zero-shot (C2)":  {"modelo":"Gemini 2.5 Flash","estrategia":"Zero-shot","precision":58.6,"recall":58.6,"f1":58.6,"kappa":0.4543},
    "Gemini — Few-shot":        {"modelo":"Gemini 2.5 Flash","estrategia":"Few-shot", "precision":64.0,"recall":55.2,"f1":59.3,"kappa":0.4751},
    "Gemini — CoT":             {"modelo":"Gemini 2.5 Flash","estrategia":"CoT",      "precision":53.6,"recall":51.7,"f1":52.6,"kappa":0.3788},
    "OpenAI — Zero-shot (C2)":  {"modelo":"GPT-4o-mini",     "estrategia":"Zero-shot","precision":61.9,"recall":44.8,"f1":52.0,"kappa":0.3977},
    "OpenAI — Few-shot":        {"modelo":"GPT-4o-mini",     "estrategia":"Few-shot", "precision":68.2,"recall":51.7,"f1":58.8,"kappa":0.4798},
    "OpenAI — CoT":             {"modelo":"GPT-4o-mini",     "estrategia":"CoT",      "precision":0.0, "recall":0.0, "f1":0.0, "kappa":0.0},
}

BASELINE = {
    "Gemini Zero-shot (Camada 1)": {"modelo":"Gemini 2.5 Flash","precision":85.0,"recall":58.6,"f1":69.4,"kappa":0.6186},
    "OpenAI Zero-shot (Camada 1)": {"modelo":"GPT-4o-mini",     "precision":83.3,"recall":17.2,"f1":28.6,"kappa":0.2212},
}

with st.sidebar:
    st.markdown("## RE-LLM Framework")
    st.markdown("**Mestrado — UNIFESP 2026**")
    st.markdown("---")
    st.markdown("**Pesquisador:** Rafael Barbosa")
    st.markdown("**Orientador:** Prof. Dr. Luiz E. G. Martins")
    st.markdown("---")
    pagina = st.radio("Navegacao", ["Dashboard Principal","Experimentos Detalhados","Camada 2 — Prompt Engineering","Roadmap da Pesquisa","Datasets"])
    st.markdown("---")
    st.caption(f"Atualizado em {datetime.now().strftime('%d/%m/%Y %H:%M')}")

st.title("RE-LLM Framework — UNIFESP")
st.caption("Aplicacao de Large Language Models em Engenharia de Requisitos | Camada 1 — Avaliacao Cientifica")

if pagina == "Dashboard Principal":
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Experimentos", "12")
    c2.metric("Requisitos analisados", "236")
    c3.metric("Melhor F1", "69.4%", "Gemini")
    c4.metric("Melhor Kappa", "0.62", "Substancial")
    c5.metric("Modelos", "2", "Gemini + OpenAI")
    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Metricas — PROMISE NFR")
        fig = go.Figure()
        metricas = ["Precision","Recall","F1-Score","Kappa x100"]
        fig.add_trace(go.Bar(name="Gemini 2.5 Flash", x=metricas, y=[85.0,58.6,69.4,61.86], marker_color="#534AB7", text=["85.0%","58.6%","69.4%","61.9%"], textposition="outside"))
        fig.add_trace(go.Bar(name="GPT-4o-mini",      x=metricas, y=[83.3,17.2,28.6,22.12], marker_color="#888780", text=["83.3%","17.2%","28.6%","22.1%"], textposition="outside"))
        fig.update_layout(barmode="group", yaxis_range=[0,115], height=320, plot_bgcolor="#1E1E2E", paper_bgcolor="#1E1E2E", legend=dict(orientation="h",y=-0.25))
        fig.update_yaxes(gridcolor="#333355", color="#CCCCDD", zerolinecolor="#333355")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### Falsos Positivos — Bomba de Insulina")
        fig2 = go.Figure()
        cenarios = ["Gemini curto","GPT-4o curto","Gemini completo","GPT-4o completo"]
        fps = [26, 0, 27, 5]
        fig2.add_trace(go.Bar(x=cenarios, y=fps, marker_color=["#534AB7","#888780","#534AB7","#888780"], text=fps, textposition="outside"))
        fig2.add_hline(y=0, line_dash="dash", line_color="#0F6E56", annotation_text="Gabarito: 0 problemas")
        fig2.update_layout(yaxis_range=[0,32], height=320, showlegend=False, plot_bgcolor="#1E1E2E", paper_bgcolor="#1E1E2E")
        fig2.update_yaxes(gridcolor="#333355")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("#### Perfil comparativo dos modelos")
    cats = ["Precision (PROMISE)","Recall (PROMISE)","F1 (PROMISE)","Especificidade Bomba curta","Especificidade Bomba completo"]
    fig3 = go.Figure()
    fig3.add_trace(go.Scatterpolar(r=[85.0,58.6,69.4,0.0,0.0],   theta=cats, fill="toself", name="Gemini 2.5 Flash", line_color="#534AB7", fillcolor="rgba(83,74,183,0.15)"))
    fig3.add_trace(go.Scatterpolar(r=[83.3,17.2,28.6,100.0,81.5], theta=cats, fill="toself", name="GPT-4o-mini",      line_color="#888780", fillcolor="rgba(136,135,128,0.15)"))
    fig3.update_layout(polar=dict(bgcolor="#1E1E2E", radialaxis=dict(range=[0,100], gridcolor="#333355", color="#CCCCDD"), angularaxis=dict(gridcolor="#333355", color="#CCCCDD")), height=400, paper_bgcolor="#1E1E2E", legend=dict(orientation="h",y=-0.1))
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("---")
    st.markdown("#### Achados Principais")
    col_a, col_b, col_c = st.columns(3)
    col_a.info("**Gemini superior em deteccao**\n\nF1=69.4% vs 28.6%. Recall 58.6% vs 17.2%. Detectou 100% dos conflitos.")
    col_b.success("**GPT-4o superior em especificidade**\n\nZero falsos positivos em requisitos Volere sem problemas.")
    col_c.warning("**Estrategia hibrida recomendada**\n\nGemini como primeiro filtro, GPT-4o-mini para refinar.")

elif pagina == "Experimentos Detalhados":
    st.markdown("### Experimentos Realizados")
    exp_sel = st.selectbox("Selecione o experimento:", list(EXPERIMENTOS.keys()))
    exp = EXPERIMENTOS[exp_sel]
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Dataset", exp["dataset"])
    c2.metric("Modelo",  exp["modelo"])
    c3.metric("Requisitos", exp["n"])
    c4.metric("Contexto", exp["contexto"])
    st.markdown("---")
    if exp["gabarito"] > 0:
        c1,c2,c3,c4 = st.columns(4)
        c1.metric("Precision",     f"{exp['precision']:.1f}%")
        c2.metric("Recall",        f"{exp['recall']:.1f}%")
        c3.metric("F1-Score",      f"{exp['f1']:.1f}%")
        c4.metric("Kappa",         f"{exp['kappa']:.4f}")
        c5,c6,c7 = st.columns(3)
        c5.metric("VP", exp["vp"])
        c6.metric("FP", exp["fp"])
        c7.metric("FN", exp["fn"])
    else:
        c1, c2 = st.columns(2)
        c1.metric("Falsos Positivos", exp["fp"])
        espec = round((1 - exp["fp"]/exp["n"])*100, 1) if exp["n"] > 0 else 0
        c2.metric("Especificidade", f"{espec}%")
    st.markdown("---")
    df = pd.DataFrame([{"Experimento":k,"Dataset":v["dataset"],"Modelo":v["modelo"],"Contexto":v["contexto"],"Gabarito":v["gabarito"],"Detectados":v["detectados"],"FP":v["fp"],"FN":v["fn"],"Precision":f"{v['precision']:.1f}%","Recall":f"{v['recall']:.1f}%","F1":f"{v['f1']:.1f}%","Kappa":f"{v['kappa']:.4f}"} for k,v in EXPERIMENTOS.items()])
    st.dataframe(df, use_container_width=True, hide_index=True)


elif pagina == "Camada 2 — Prompt Engineering":
    st.markdown("### Camada 2 — Comparacao de Estrategias de Prompt")
    st.markdown("Comparacao entre Zero-shot, Few-shot e Chain-of-Thought nos dois modelos.")
    st.markdown("---")

    # Grafico de barras agrupado — F1 por estrategia
    st.markdown("#### F1-Score por estrategia de prompt")
    fig_c2 = go.Figure()
    estrategias = ["Zero-shot\n(Camada 1)", "Zero-shot\n(Camada 2)", "Few-shot", "CoT"]
    gemini_f1 = [85.0, 58.6, 59.3, 52.6]
    openai_f1 = [28.6, 52.0, 58.8,  0.0]
    fig_c2.add_trace(go.Bar(name="Gemini 2.5 Flash", x=estrategias, y=gemini_f1,
        marker_color="#7C6FE8", text=[f"{v:.1f}%" for v in gemini_f1], textposition="outside",
        textfont=dict(color="#CCCCDD")))
    fig_c2.add_trace(go.Bar(name="GPT-4o-mini", x=estrategias, y=openai_f1,
        marker_color="#AAAAAA", text=[f"{v:.1f}%" for v in openai_f1], textposition="outside",
        textfont=dict(color="#CCCCDD")))
    fig_c2.update_layout(barmode="group", yaxis_range=[0,105], height=360,
        plot_bgcolor="#1E1E2E", paper_bgcolor="#1E1E2E",
        font=dict(color="#CCCCDD"),
        legend=dict(orientation="h", y=-0.25, font=dict(color="#CCCCDD")))
    fig_c2.update_yaxes(gridcolor="#333355", color="#CCCCDD")
    fig_c2.update_xaxes(color="#CCCCDD")
    st.plotly_chart(fig_c2, use_container_width=True)

    # Grafico Recall
    st.markdown("#### Recall por estrategia de prompt")
    gemini_rc = [58.6, 58.6, 55.2, 51.7]
    openai_rc = [17.2, 44.8, 51.7,  0.0]
    fig_rc = go.Figure()
    fig_rc.add_trace(go.Bar(name="Gemini 2.5 Flash", x=estrategias, y=gemini_rc,
        marker_color="#7C6FE8", text=[f"{v:.1f}%" for v in gemini_rc], textposition="outside",
        textfont=dict(color="#CCCCDD")))
    fig_rc.add_trace(go.Bar(name="GPT-4o-mini", x=estrategias, y=openai_rc,
        marker_color="#AAAAAA", text=[f"{v:.1f}%" for v in openai_rc], textposition="outside",
        textfont=dict(color="#CCCCDD")))
    fig_rc.update_layout(barmode="group", yaxis_range=[0,105], height=360,
        plot_bgcolor="#1E1E2E", paper_bgcolor="#1E1E2E",
        font=dict(color="#CCCCDD"),
        legend=dict(orientation="h", y=-0.25, font=dict(color="#CCCCDD")))
    fig_rc.update_yaxes(gridcolor="#333355", color="#CCCCDD")
    fig_rc.update_xaxes(color="#CCCCDD")
    st.plotly_chart(fig_rc, use_container_width=True)

    st.markdown("---")
    st.markdown("#### Tabela completa — Camada 1 baseline vs Camada 2")
    dados_tabela = [
        {"Experimento":"Gemini — Zero-shot (Camada 1 baseline)","Precision":"85.0%","Recall":"58.6%","F1":"69.4%","Kappa":"0.6186","Destaque":"Melhor Gemini"},
        {"Experimento":"Gemini — Zero-shot (Camada 2)","Precision":"58.6%","Recall":"58.6%","F1":"58.6%","Kappa":"0.4543","Destaque":""},
        {"Experimento":"Gemini — Few-shot","Precision":"64.0%","Recall":"55.2%","F1":"59.3%","Kappa":"0.4751","Destaque":""},
        {"Experimento":"Gemini — CoT","Precision":"53.6%","Recall":"51.7%","F1":"52.6%","Kappa":"0.3788","Destaque":""},
        {"Experimento":"OpenAI — Zero-shot (Camada 1 baseline)","Precision":"83.3%","Recall":"17.2%","F1":"28.6%","Kappa":"0.2212","Destaque":""},
        {"Experimento":"OpenAI — Zero-shot (Camada 2)","Precision":"61.9%","Recall":"44.8%","F1":"52.0%","Kappa":"0.3977","Destaque":""},
        {"Experimento":"OpenAI — Few-shot","Precision":"68.2%","Recall":"51.7%","F1":"58.8%","Kappa":"0.4798","Destaque":"Melhor OpenAI"},
        {"Experimento":"OpenAI — CoT","Precision":"0.0%","Recall":"0.0%","F1":"0.0%","Kappa":"0.0000","Destaque":"Falhou"},
    ]
    st.dataframe(pd.DataFrame(dados_tabela), use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("#### Achados da Camada 2")
    col1, col2, col3 = st.columns(3)
    col1.success("**Prompt original foi o melhor para Gemini**\n\nO prompt da Camada 1 superou todas as variacoes. Mais complexo nao e sempre melhor.")
    col2.info("**Few-shot transformou o GPT-4o-mini**\n\nRecall saltou de 17.2% para 51.7%. F1 subiu de 28.6% para 58.8%.")
    col3.error("**CoT falhou nos dois modelos**\n\nGemini criou tipos invalidos. GPT-4o-mini retornou categorias fora do schema — Kappa=0.0.")


elif pagina == "Roadmap da Pesquisa":
    st.markdown("### Roadmap — Camadas do Framework")
    icones = {"Concluida":"✅","Em andamento":"🔄","Proxima":"⏳","Futura":"🔮"}
    for item in ROADMAP:
        ic = icones.get(item["status"], "")
        with st.expander(f"{ic} {item['camada']} | {item['rq']} | {item['status']}", expanded=(item["status"]=="Em andamento")):
            st.markdown(item["desc"])
    st.markdown("---")
    st.markdown("**Progresso geral da pesquisa**")
    st.progress(55)
    st.caption("Camada 1 em andamento — 55% do framework concluido")
    st.markdown("---")
    st.markdown("**Proximos passos**")
    st.markdown("1. Gabarito oficial — Prof. Dr. Luiz Galvao avalia os 26 requisitos")
    st.markdown("2. Recalcular metricas com gabarito de especialista real")
    st.markdown("3. Testar variacoes de prompt: Zero-shot vs Few-shot vs Chain-of-Thought")
    st.markdown("4. Expandir dataset com mais dominios")

elif pagina == "Datasets":
    st.markdown("### Datasets Utilizados")
    tab1, tab2 = st.tabs(["PROMISE NFR", "Bomba de Insulina"])
    with tab1:
        col1, col2 = st.columns([2,1])
        with col1:
            st.markdown("**PROMISE NFR** (Cleland-Huang et al., 2007). Dataset publico amplamente utilizado em pesquisas de RE. Contem requisitos funcionais e nao-funcionais reais com problemas intencionais.")
        with col2:
            st.metric("Total requisitos", "30")
            st.metric("Problemas no gabarito", "18")
        fig = px.pie(names=["Performance","Seguranca","Usabilidade","Disponibilidade","Funcionais"], values=[5,7,5,3,10], color_discrete_sequence=["#534AB7","#457B9D","#1D9E75","#BA7517","#888780"])
        fig.update_layout(height=280, paper_bgcolor="#1E1E2E")
        st.plotly_chart(fig, use_container_width=True)
    with tab2:
        col1, col2 = st.columns([2,1])
        with col1:
            st.markdown("**Dissertacao de Felipe Rocha — UNIFESP (2021)**. Requisitos de um simulador de bomba de infusao de insulina no padrao Volere Snow Cards. Avaliados pelo Prof. Dr. Luiz Galvao como sem problemas.")
        with col2:
            st.metric("Total requisitos", "26")
            st.metric("Problemas no gabarito", "0")
            st.metric("Avaliador", "Prof. Dr. Luiz")
        dados = [{"No":n,"Descricao":d} for n,d in [("1","Ligar o equipamento"),("2","Desligar o equipamento"),("3","Ajustar a hora"),("4.1","Iniciar infusao basal"),("4.2","Pausar infusao basal"),("4.3","Parar infusao basal"),("5","Configurar basal temporario"),("6.1","Iniciar bolus padrao"),("6.2","Iniciar bolus estendido"),("7","Cancelar bolus em andamento"),("8","Realizar microinfusao"),("9","Mostrar insulina ativa"),("10","Configurar perfil basal"),("11","Mostrar niveis dos componentes"),("12.1","Verificar bateria"),("12.2","Verificar reservatorio"),("12.3","Verificar oclusao"),("13.1","Preparar troca bateria"),("13.2","Preparar troca reservatorio"),("14","Desativar alarme sonoro"),("15.1","Ajustar glicemia alvo"),("15.2","Ajustar fator sensibilidade"),("15.3","Ajustar razao carboidrato/insulina"),("16","Ajustar tempo atuacao insulina"),("17.1","Ajustar dose maxima basal"),("17.2","Ajustar dose maxima bolus")]]
        st.dataframe(pd.DataFrame(dados), use_container_width=True, hide_index=True)
        st.markdown("---")
        st.markdown("#### Classificacao Individual por Requisito")
        st.markdown("Comparacao requisito a requisito: gabarito do Prof. Luiz vs classificacao dos modelos.")
        st.markdown("Gabarito oficial: **todos os 26 requisitos SEM PROBLEMA** (Prof. Dr. Luiz E. G. Martins)")

        GEMINI_SUGESTOES = {'REQ-02': 'Especificar mecanismo de confirmacao: ex: O usuario confirma atraves de prompt no display com opcoes Sim ou Nao.', 'REQ-03': 'Especificar interface: ex: O usuario entra com o novo horario utilizando botoes de incremento/decremento no formato HH:MM.', 'REQ-04': 'Definir IUR no glossario e esclarecer: O sistema distribui as microinfusoes uniformemente com ponto medio no segundo 1800.', 'REQ-05': 'Especificar: O usuario seleciona Pausar Infusao Basal atraves de botao dedicado no display ou menu de funcoes.', 'REQ-06': 'Especificar: O usuario seleciona Parar Infusao Basal atraves de menu de funcoes e confirma a intencao.', 'REQ-07': 'Especificar interface de entrada para fator de multiplicacao e tempo de duracao. Referenciar definicao de IUR.', 'REQ-08': 'Especificar: O usuario entra com glicemia e carboidratos atraves de campos numericos no display. Definir acronimos.', 'REQ-09': 'Esclarecer: A dose BDF e dividida em doses de 0.3UI distribuidas no tempo. A dose BDC e infundida imediatamente.', 'REQ-10': 'Especificar: O usuario seleciona Cancelar Bolus atraves de botao dedicado e confirma a intencao.', 'REQ-12': 'Especificar: O usuario seleciona Insulina Ativa no menu principal. Referenciar tempo configurado em REQ-24.', 'REQ-13': 'Especificar interface: O usuario ajusta IUR entre 0.0 e 10.0 UI/h para cada slot usando botoes de incremento.', 'REQ-14': 'Definir TBR e TIUR no glossario. Especificar: O usuario seleciona Niveis de Componentes no menu principal.', 'REQ-15': 'Definir caracteristicas do alerta: acionar alerta sonoro padrao uma vez. Alarme: beep a cada 7s com icone no display.', 'REQ-16': 'Definir caracteristicas do alerta: acionar alerta sonoro padrao uma vez. Alarme: beep a cada 7s com icone no display.', 'REQ-17': 'Especificar limiar do sensor. Definir alarme: emitir beep a cada 3s com icone de oclusao e mensagem de erro no display.', 'REQ-18': 'Especificar: O usuario seleciona Trocar Bateria no menu e confirma atraves de prompt com opcoes Sim ou Nao.', 'REQ-19': 'Especificar: O usuario seleciona Trocar Reservatorio no menu e confirma. Para retomar pressionar botao OK no display.', 'REQ-20': 'Esclarecer: Enquanto alarme desativado e possivel selecionar mesma funcao para estender silencio por mais 40 segundos.', 'REQ-21': 'Especificar: O usuario entra com valor entre 80 e 180 mg/dl usando botoes de incremento e confirma com botao OK.', 'REQ-22': 'Especificar: O usuario entra com valor entre 10 e 400 mg/dl/UI usando botoes de incremento e confirma com botao OK.', 'REQ-23': 'Especificar: O usuario entra com valor entre 1 e 200 g/UI usando botoes de incremento e confirma com botao OK.', 'REQ-24': 'Especificar: O usuario seleciona tempo de duracao (2h, 2.5h, 3h, 3.5h, 4h) atraves de lista de opcoes.', 'REQ-25': 'Especificar: O usuario seleciona dose maxima basal entre 2 e 18 UI utilizando botoes de incremento/decremento.', 'REQ-26': 'Especificar: O usuario seleciona dose maxima bolus entre 10 e 90 UI utilizando botoes de incremento/decremento.'}
        OPENAI_SUGESTOES = {'REQ-03': 'Especificar claramente os passos que o usuario deve seguir para acessar a funcao de ajuste de hora.', 'REQ-04.1': 'Incluir detalhes sobre como o usuario seleciona o perfil para a infusao basal.', 'REQ-07': 'Adicionar detalhes sobre o processo de selecao do basal temporario pelo usuario.', 'REQ-12': 'Definir claramente como a quantidade de insulina ativa e calculada e apresentada no display.', 'REQ-20': 'Especificar o que significa permanecer ligados e como isso deve ser visualizado pelo usuario.'}
        GEMINI_FP = {
            "REQ-02":("INC","Frase confirmar a intencao carece de detalhes sobre como o usuario realiza essa confirmacao."),
            "REQ-03":("INC","Frases confirmar a intencao e entrar com o novo horario carecem de detalhes especificos."),
            "REQ-04":("INC+AMB","Termo IUR nao definido. Centralizando no segundo 1800 e ambiguo."),
            "REQ-05":("INC","Metodo para selecionar pausar infusao nao especificado."),
            "REQ-06":("INC","Metodo para selecionar parar infusao nao especificado."),
            "REQ-07":("INC","Metodo para selecionar basal temporario nao especificado. IUR nao definido."),
            "REQ-08":("INC","Metodo para entrada de glicemia e carboidratos nao especificado. Acronimos nao definidos."),
            "REQ-09":("INC+AMB","Metodo de entrada nao especificado. Componente de correcao do bolus estendido ambiguo."),
            "REQ-10":("INC","Metodo para selecionar cancelar bolus nao especificado."),
            "REQ-12":("INC","Metodo para selecionar funcao nao especificado. Parametro de tempo nao linkado."),
            "REQ-13":("INC","Metodo para selecionar perfil e ajustar valores nao especificado."),
            "REQ-14":("INC","Acronimos TBR e TIUR nao definidos."),
            "REQ-15":("AMB","beep e alarme da bateria sao vagos. Natureza dos alertas nao especificada."),
            "REQ-16":("AMB","beep e alarme do reservatorio sao vagos. Natureza dos alertas nao especificada."),
            "REQ-17":("INC+AMB","Limiar do sensor nao especificado. alarme de oclusao vago."),
            "REQ-18":("INC","Metodo para selecionar funcao e confirmar intencao nao especificado."),
            "REQ-19":("INC","Metodo para selecionar funcao nao especificado. botao vagamente definido."),
            "REQ-20":("INC+AMB","Metodo para selecionar funcao nao especificado. reativa-lo e ambiguo."),
            "REQ-21":("INC","Metodo para entrar com valor nao especificado."),
            "REQ-22":("INC","Metodo para entrar com valor nao especificado."),
            "REQ-23":("INC","Metodo para entrar com valor nao especificado."),
            "REQ-24":("INC","Metodo para selecionar valor nao especificado."),
            "REQ-25":("INC","Metodo para selecionar dose maxima nao especificado."),
            "REQ-26":("INC","Metodo para selecionar dose maxima bolus nao especificado."),
        }
        OPENAI_FP = {
            "REQ-03":  ("INC","Nao especifica como o usuario deve entrar na funcao para confirmar e alterar horario."),
            "REQ-04.1":("INC","Nao esta claro como o usuario deve escolher o perfil para infusao basal."),
            "REQ-07":  ("INC","Falta informacao sobre como o usuario deve selecionar o basal temporario."),
            "REQ-12":  ("AMB","de acordo com as infusoes bolus realizadas pode ser interpretado de diferentes maneiras."),
            "REQ-20":  ("AMB","os icones de alarme devem permanecer ligados e vago."),
        }
        REQS_BOMBA = [
            "REQ-01","REQ-02","REQ-03","REQ-04","REQ-04.1","REQ-05","REQ-06",
            "REQ-07","REQ-08","REQ-09","REQ-10","REQ-11","REQ-12","REQ-13",
            "REQ-14","REQ-15","REQ-16","REQ-17","REQ-18","REQ-19","REQ-20",
            "REQ-21","REQ-22","REQ-23","REQ-24","REQ-25","REQ-26",
        ]
        DESCS = {
            "REQ-01":"Ligar o equipamento","REQ-02":"Desligar o equipamento",
            "REQ-03":"Ajustar a hora","REQ-04":"Iniciar a infusao basal",
            "REQ-04.1":"Iniciar a infusao basal (criterio)","REQ-05":"Pausar a infusao basal",
            "REQ-06":"Parar infusao basal","REQ-07":"Configurar e iniciar o basal temporario",
            "REQ-08":"Iniciar infusao bolus padrao","REQ-09":"Iniciar infusao bolus estendido",
            "REQ-10":"Cancelar a infusao bolus em andamento","REQ-11":"Realizar uma microinfusao",
            "REQ-12":"Mostrar a insulina ativa no display","REQ-13":"Configurar o perfil basal",
            "REQ-14":"Mostrar os niveis dos componentes","REQ-15":"Verificar bateria",
            "REQ-16":"Verificar reservatorio","REQ-17":"Verificar oclusao",
            "REQ-18":"Preparar para troca da bateria","REQ-19":"Preparar para troca do reservatorio",
            "REQ-20":"Desativar o alarme sonoro","REQ-21":"Ajustar a glicemia alvo",
            "REQ-22":"Ajustar o fator de sensibilidade","REQ-23":"Ajustar a razao carboidrato/insulina",
            "REQ-24":"Ajustar o tempo de atuacao da insulina","REQ-25":"Ajustar a dose maxima basal",
            "REQ-26":"Ajustar a dose maxima bolus",
        }

        # Filtros
        col_f1, col_f2 = st.columns(2)
        with col_f1:
            filtro_modelo = st.selectbox("Filtrar por modelo:", ["Ambos", "Gemini 2.5 Flash", "GPT-4o-mini"])
        with col_f2:
            filtro_tipo = st.selectbox("Filtrar por tipo:", ["Todos", "Apenas falsos positivos", "Sem problema (correto)"])

        linhas = []
        for rid in REQS_BOMBA:
            g = GEMINI_FP.get(rid)
            o = OPENAI_FP.get(rid)
            g_tipo  = g[0] if g else "—"
            g_prob  = g[1][:70]+"..." if g and len(g[1])>70 else (g[1] if g else "Sem problema detectado")
            o_tipo  = o[0] if o else "—"
            o_prob  = o[1][:70]+"..." if o and len(o[1])>70 else (o[1] if o else "Sem problema detectado")

            # Aplicar filtros
            tem_fp_gemini = g is not None
            tem_fp_openai = o is not None
            if filtro_modelo == "Gemini 2.5 Flash":
                if filtro_tipo == "Apenas falsos positivos" and not tem_fp_gemini: continue
                if filtro_tipo == "Sem problema (correto)" and tem_fp_gemini: continue
            elif filtro_modelo == "GPT-4o-mini":
                if filtro_tipo == "Apenas falsos positivos" and not tem_fp_openai: continue
                if filtro_tipo == "Sem problema (correto)" and tem_fp_openai: continue
            else:
                if filtro_tipo == "Apenas falsos positivos" and not tem_fp_gemini and not tem_fp_openai: continue
                if filtro_tipo == "Sem problema (correto)" and (tem_fp_gemini or tem_fp_openai): continue

            g_sug = GEMINI_SUGESTOES.get(rid, "—")
            o_sug = OPENAI_SUGESTOES.get(rid, "—")
            linhas.append({
                "Req.": rid,
                "Descricao": DESCS.get(rid, ""),
                "Gabarito": "SEM PROBLEMA",
                "Gemini — Tipo": g_tipo,
                "Gemini — Problema": g_prob,
                "Gemini — Sugestao": g_sug if tem_fp_gemini else "—",
                "OpenAI — Tipo": o_tipo,
                "OpenAI — Problema": o_prob,
                "OpenAI — Sugestao": o_sug if tem_fp_openai else "—",
                "FP Gemini": "SIM" if tem_fp_gemini else "nao",
                "FP OpenAI": "SIM" if tem_fp_openai else "nao",
            })

        if linhas:
            df_ind = pd.DataFrame(linhas)
            st.dataframe(
                df_ind,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Gabarito":    st.column_config.TextColumn(width="small"),
                    "Gemini — Tipo": st.column_config.TextColumn(width="small"),
                    "OpenAI — Tipo": st.column_config.TextColumn(width="small"),
                    "FP Gemini":   st.column_config.TextColumn(width="small"),
                    "FP OpenAI":   st.column_config.TextColumn(width="small"),
                }
            )
            col_m1, col_m2, col_m3 = st.columns(3)
            fp_g = sum(1 for l in linhas if l["FP Gemini"]=="SIM")
            fp_o = sum(1 for l in linhas if l["FP OpenAI"]=="SIM")
            col_m1.metric("Requisitos exibidos", len(linhas))
            col_m2.metric("FP Gemini (exibidos)", fp_g)
            col_m3.metric("FP OpenAI (exibidos)", fp_o)
        else:
            st.info("Nenhum requisito encontrado com os filtros selecionados.")


st.markdown("---")
st.caption("RE-LLM Framework | UNIFESP | Mestrado em Ciencia da Computacao | Rafael Barbosa | 2026")
