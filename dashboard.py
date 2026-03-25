import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import json
from datetime import datetime

# ── Configuração da página ─────────────────────────────────────────────────────
st.set_page_config(
    page_title="RE-LLM Framework — UNIFESP",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── CSS customizado ────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main-title {
        font-size: 2rem; font-weight: 700;
        color: #1D3557; margin-bottom: 0;
    }
    .sub-title {
        font-size: 1rem; color: #457B9D;
        margin-bottom: 1.5rem;
    }
    .metric-card {
        background: #f8f9fa; border-radius: 10px;
        padding: 1rem; text-align: center;
        border: 1px solid #dee2e6;
    }
    .metric-value {
        font-size: 2rem; font-weight: 700;
        color: #534AB7;
    }
    .metric-label {
        font-size: 0.85rem; color: #6c757d;
    }
    .status-done   { color: #0F6E56; font-weight: bold; }
    .status-active { color: #534AB7; font-weight: bold; }
    .status-next   { color: #BA7517; font-weight: bold; }
    .status-future { color: #888780; }
    .section-header {
        background: #1D3557; color: white;
        padding: 0.5rem 1rem; border-radius: 8px;
        margin: 1rem 0 0.5rem 0; font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# ── Dados dos experimentos ─────────────────────────────────────────────────────
EXPERIMENTOS = {
    "PROMISE NFR — Gemini 2.5 Flash": {
        "dataset": "PROMISE NFR", "modelo": "Gemini 2.5 Flash",
        "contexto": "Descrição curta", "n_requisitos": 30,
        "gabarito": 18, "detectados": 20,
        "precision": 85.0, "recall": 58.6, "f1": 69.4, "kappa": 0.6186,
        "vp": 17, "fp": 3, "fn": 1, "vn": 88,
        "ambiguidades": 10, "incompletudes": 8, "conflitos": 2,
        "cor": "#534AB7", "status": "concluído"
    },
    "PROMISE NFR — GPT-4o-mini": {
        "dataset": "PROMISE NFR", "modelo": "GPT-4o-mini",
        "contexto": "Descrição curta", "n_requisitos": 30,
        "gabarito": 18, "detectados": 6,
        "precision": 83.3, "recall": 17.2, "f1": 28.6, "kappa": 0.2212,
        "vp": 5, "fp": 1, "fn": 13, "vn": 90,
        "ambiguidades": 5, "incompletudes": 1, "conflitos": 0,
        "cor": "#888780", "status": "concluído"
    },
    "Bomba Insulina — Gemini (curto)": {
        "dataset": "Bomba de Insulina", "modelo": "Gemini 2.5 Flash",
        "contexto": "Descrição curta", "n_requisitos": 26,
        "gabarito": 0, "detectados": 26,
        "precision": 0.0, "recall": 0.0, "f1": 0.0, "kappa": 0.0,
        "vp": 0, "fp": 26, "fn": 0, "vn": 0,
        "ambiguidades": 1, "incompletudes": 24, "conflitos": 0,
        "cor": "#534AB7", "status": "concluído"
    },
    "Bomba Insulina — GPT-4o (curto)": {
        "dataset": "Bomba de Insulina", "modelo": "GPT-4o-mini",
        "contexto": "Descrição curta", "n_requisitos": 26,
        "gabarito": 0, "detectados": 0,
        "precision": 0.0, "recall": 0.0, "f1": 0.0, "kappa": 0.0,
        "vp": 0, "fp": 0, "fn": 0, "vn": 0,
        "ambiguidades": 0, "incompletudes": 0, "conflitos": 0,
        "cor": "#888780", "status": "concluído"
    },
    "Bomba Insulina — Gemini (completo)": {
        "dataset": "Bomba de Insulina", "modelo": "Gemini 2.5 Flash",
        "contexto": "Completo Volere", "n_requisitos": 26,
        "gabarito": 0, "detectados": 27,
        "precision": 0.0, "recall": 0.0, "f1": 0.0, "kappa": 0.0,
        "vp": 0, "fp": 27, "fn": 0, "vn": 0,
        "ambiguidades": 6, "incompletudes": 21, "conflitos": 0,
        "cor": "#534AB7", "status": "concluído"
    },
    "Bomba Insulina — GPT-4o (completo)": {
        "dataset": "Bomba de Insulina", "modelo": "GPT-4o-mini",
        "contexto": "Completo Volere", "n_requisitos": 26,
        "gabarito": 0, "detectados": 5,
        "precision": 0.0, "recall": 0.0, "f1": 0.0, "kappa": 0.0,
        "vp": 0, "fp": 5, "fn": 0, "vn": 0,
        "ambiguidades": 2, "incompletudes": 3, "conflitos": 0,
        "cor": "#888780", "status": "concluído"
    },
}

ROADMAP = [
    {"camada": "Base Técnica",       "rq": "RQ1/3", "status": "✅ Concluída",
     "desc": "Framework Python com Gemini + OpenAI · Módulos de elicitação, validação e especificação"},
    {"camada": "Camada 1 — Avaliação Científica", "rq": "RQ2",  "status": "🔄 Em andamento",
     "desc": "Precision · Recall · F1 · Kappa · 4 experimentos realizados · Gabarito especialista pendente"},
    {"camada": "Camada 2 — Comparação Empírica", "rq": "RQ2/3", "status": "⏳ Próxima",
     "desc": "Variações de prompt engineering · Chain-of-Thought · Few-shot · Mais datasets"},
    {"camada": "Camada 3 — Dados Reais",          "rq": "RQ4/5", "status": "🔮 Futura",
     "desc": "Caso industrial real · Rastreabilidade · Gestão de mudanças"},
]

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/2/2e/UNIFESP_logo.svg/220px-UNIFESP_logo.svg.png", width=160)
    st.markdown("---")
    st.markdown("**RE-LLM Framework**")
    st.markdown("Mestrado em Ciência da Computação")
    st.markdown("UNIFESP — 2026")
    st.markdown("---")
    st.markdown("**Pesquisador:** Rafael Barbosa")
    st.markdown("**Orientador:** Prof. Dr. Luiz E. G. Martins")
    st.markdown("---")
    pagina = st.radio("Navegação", [
        "📊 Dashboard Principal",
        "🔬 Experimentos Detalhados",
        "📋 Roadmap da Pesquisa",
        "📁 Datasets",
    ])
    st.markdown("---")
    st.markdown(f"*Atualizado em {datetime.now().strftime('%d/%m/%Y %H:%M')}*")

# ── Cabeçalho ──────────────────────────────────────────────────────────────────
st.markdown('<p class="main-title">🎓 RE-LLM Framework — UNIFESP</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Aplicação de Large Language Models em Engenharia de Requisitos · Camada 1 — Avaliação Científica</p>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
if pagina == "📊 Dashboard Principal":
# ══════════════════════════════════════════════════════════════════════════════

    # Cards de resumo
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        st.metric("Experimentos realizados", "6", delta="Camada 1")
    with c2:
        st.metric("Requisitos analisados", "56", delta="2 datasets")
    with c3:
        st.metric("Melhor F1-Score", "69.4%", delta="Gemini — PROMISE")
    with c4:
        st.metric("Melhor Kappa", "0.62", delta="Substancial")
    with c5:
        st.metric("Modelos comparados", "2", delta="Gemini + OpenAI")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Métricas — PROMISE NFR")
        fig = go.Figure()
        metricas = ["Precision", "Recall", "F1-Score", "Kappa×100"]
        gemini_v = [85.0, 58.6, 69.4, 61.86]
        openai_v = [83.3, 17.2, 28.6, 22.12]
        fig.add_trace(go.Bar(name="Gemini 2.5 Flash", x=metricas, y=gemini_v,
            marker_color="#534AB7", text=[f"{v:.1f}%" for v in gemini_v],
            textposition="outside"))
        fig.add_trace(go.Bar(name="GPT-4o-mini", x=metricas, y=openai_v,
            marker_color="#888780", text=[f"{v:.1f}%" for v in openai_v],
            textposition="outside"))
        fig.update_layout(barmode="group", yaxis_range=[0,110],
            height=320, margin=dict(t=20,b=20),
            legend=dict(orientation="h", y=-0.2),
            plot_bgcolor="#1E1E2E", paper_bgcolor="#1E1E2E")
        fig.update_yaxes(gridcolor="#333355", color="#CCCCDD", zerolinecolor="#333355")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### Falsos Positivos — Bomba de Insulina")
        fig2 = go.Figure()
        cenarios = ["Gemini\ncurto", "GPT-4o\ncurto", "Gemini\ncompleto", "GPT-4o\ncompleto"]
        fps = [26, 0, 27, 5]
        cores = ["#534AB7", "#888780", "#534AB7", "#888780"]
        fig2.add_trace(go.Bar(x=cenarios, y=fps, marker_color=cores,
            text=fps, textposition="outside",
            name="Falsos Positivos"))
        fig2.add_hline(y=0, line_dash="dash", line_color="#0F6E56",
            annotation_text="Gabarito: 0 problemas", annotation_position="top right")
        fig2.update_layout(yaxis_range=[0,32], height=320,
            margin=dict(t=20,b=20), showlegend=False,
            plot_bgcolor="#1E1E2E", paper_bgcolor="#1E1E2E")
        fig2.update_yaxes(gridcolor="#333355")
        st.plotly_chart(fig2, use_container_width=True)

    # Radar
    st.markdown("#### Perfil comparativo dos modelos")
    cats = ["Precision<br>(PROMISE)", "Recall<br>(PROMISE)", "F1<br>(PROMISE)",
            "Especificidade<br>Bomba curta", "Especificidade<br>Bomba completo"]
    fig3 = go.Figure()
    fig3.add_trace(go.Scatterpolar(
        r=[85.0, 58.6, 69.4, 0.0, 0.0], theta=cats, fill="toself",
        name="Gemini 2.5 Flash", line_color="#534AB7",
        fillcolor="rgba(83,74,183,0.15)"))
    fig3.add_trace(go.Scatterpolar(
        r=[83.3, 17.2, 28.6, 100.0, 81.5], theta=cats, fill="toself",
        name="GPT-4o-mini", line_color="#888780",
        fillcolor="rgba(136,135,128,0.15)"))
    fig3.update_layout(polar=dict(bgcolor="#1E1E2E", radialaxis=dict(range=[0,100], gridcolor="#333355", color="#CCCCDD"), angularaxis=dict(gridcolor="#333355", color="#CCCCDD")),
        height=380, margin=dict(t=20,b=20),
        legend=dict(orientation="h", y=-0.1),
        paper_bgcolor="#1E1E2E")
    st.plotly_chart(fig3, use_container_width=True)

    # Achados principais
    st.markdown("#### 🔑 Achados Principais")
    col_a, col_b, col_c = st.columns(3)
    with col_a:
        st.info("**Gemini superior em detecção**\n\nF1=69.4% vs 28.6% · Recall 58.6% vs 17.2% · Detectou 100% dos conflitos no PROMISE NFR")
    with col_b:
        st.success("**GPT-4o superior em especificidade**\n\nZero falsos positivos em requisitos Volere (descrição curta) · Menos ruído para o analista")
    with col_c:
        st.warning("**Estratégia híbrida recomendada**\n\nUsar Gemini como primeiro filtro e GPT-4o-mini para refinar — combina o melhor dos dois perfis")

# ══════════════════════════════════════════════════════════════════════════════
elif pagina == "🔬 Experimentos Detalhados":
# ══════════════════════════════════════════════════════════════════════════════

    st.markdown("### Experimentos Realizados")

    exp_selecionado = st.selectbox("Selecione o experimento:", list(EXPERIMENTOS.keys()))
    exp = EXPERIMENTOS[exp_selecionado]

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Dataset",    exp["dataset"])
    col2.metric("Modelo",     exp["modelo"])
    col3.metric("Requisitos", exp["n_requisitos"])
    col4.metric("Contexto",   exp["contexto"])

    st.markdown("---")

    if exp["gabarito"] > 0:
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Precision",     f"{exp['precision']:.1f}%")
        col2.metric("Recall",        f"{exp['recall']:.1f}%")
        col3.metric("F1-Score",      f"{exp['f1']:.1f}%")
        col4.metric("Cohen's Kappa", f"{exp['kappa']:.4f}")

        col5, col6, col7, col8 = st.columns(4)
        col5.metric("Verdadeiros Positivos", exp["vp"])
        col6.metric("Falsos Positivos",      exp["fp"], delta_color="inverse")
        col7.metric("Falsos Negativos",      exp["fn"], delta_color="inverse")
        col8.metric("Verdadeiros Negativos", exp["vn"])

        # Gráfico de pizza
        fig_pie = go.Figure(go.Pie(
            labels=["Ambiguidades", "Incompletudes", "Conflitos"],
            values=[exp["ambiguidades"], exp["incompletudes"], exp["conflitos"]],
            hole=0.4,
            marker_colors=["#FFF8E1", "#E3F2FD", "#FFEBEE"],
            marker_line=dict(color=["#BA7517","#185FA5","#C0392B"], width=2)
        ))
        fig_pie.update_layout(height=280, margin=dict(t=20,b=20),
            paper_bgcolor="#1E1E2E")
        st.plotly_chart(fig_pie, use_container_width=True)
    else:
        st.markdown("**Dataset de controle** — gabarito: 0 problemas (requisitos bem escritos)")
        col1, col2 = st.columns(2)
        col1.metric("Falsos Positivos gerados", exp["fp"],
            delta=f"{'Alto' if exp['fp'] > 5 else 'Baixo'} — {'ruído' if exp['fp'] > 5 else 'bom'}")
        col2.metric("Especificidade",
            f"{(1 - exp['fp']/exp['n_requisitos'])*100:.1f}%" if exp["n_requisitos"] > 0 else "—")

    st.markdown("---")
    st.markdown("**Tabela comparativa de todos os experimentos**")
    df = pd.DataFrame([{
        "Experimento": k,
        "Dataset": v["dataset"],
        "Modelo": v["modelo"],
        "Contexto": v["contexto"],
        "Gabarito": v["gabarito"],
        "Detectados": v["detectados"],
        "FP": v["fp"],
        "FN": v["fn"],
        "Precision": f"{v['precision']:.1f}%",
        "Recall": f"{v['recall']:.1f}%",
        "F1": f"{v['f1']:.1f}%",
        "Kappa": f"{v['kappa']:.4f}",
    } for k, v in EXPERIMENTOS.items()])
    st.dataframe(df, use_container_width=True, hide_index=True)

# ══════════════════════════════════════════════════════════════════════════════
elif pagina == "📋 Roadmap da Pesquisa":
# ══════════════════════════════════════════════════════════════════════════════

    st.markdown("### Roadmap — Camadas do Framework")
    st.markdown("Acompanhe o progresso da pesquisa de mestrado em tempo real.")
    st.markdown("---")

    for item in ROADMAP:
        status = item["status"]
        if "✅" in status:
            cor = "green"
        elif "🔄" in status:
            cor = "blue"
        elif "⏳" in status:
            cor = "orange"
        else:
            cor = "gray"

        with st.expander(f"{status}  ·  **{item['camada']}**  ·  `{item['rq']}`", expanded=("🔄" in status)):
            st.markdown(item["desc"])

    st.markdown("---")
    st.markdown("### Progresso geral")
    progresso = 35
    st.progress(progresso / 100)
    st.caption(f"Camada 1 em andamento — {progresso}% do framework concluído")

    st.markdown("---")
    st.markdown("### Próximos passos imediatos")
    st.markdown("""
    1. **Gabarito oficial** — Prof. Dr. Luiz Galvão avalia os 26 requisitos da Bomba de Insulina
    2. **Recalcular métricas** — com gabarito de especialista real (maior rigor metodológico)
    3. **Prompt engineering** — testar Zero-shot vs Few-shot vs Chain-of-Thought
    4. **Expandir dataset** — incluir mais domínios além de PROMISE NFR e Bomba de Insulina
    """)

# ══════════════════════════════════════════════════════════════════════════════
elif pagina == "📁 Datasets":
# ══════════════════════════════════════════════════════════════════════════════

    st.markdown("### Datasets Utilizados")

    tab1, tab2 = st.tabs(["PROMISE NFR", "Bomba de Insulina — F. Rocha"])

    with tab1:
        col1, col2 = st.columns([2,1])
        with col1:
            st.markdown("""
            **PROMISE NFR** (Cleland-Huang et al., 2007)

            Dataset público amplamente utilizado em pesquisas de RE.
            Contém requisitos funcionais e não-funcionais reais de sistemas de software,
            com problemas de qualidade intencionais distribuídos por categoria.

            **Referência:** Cleland-Huang, J. et al. (2007). A machine learning approach
            for tracing regulatory codes to product specific requirements.
            """)
        with col2:
            st.metric("Total requisitos", "30")
            st.metric("Funcionais", "10")
            st.metric("Não-funcionais", "20")
            st.metric("Problemas no gabarito", "18")

        fig = px.pie(
            names=["Performance", "Segurança", "Usabilidade", "Disponibilidade", "Funcionais"],
            values=[5, 7, 5, 3, 10],
            color_discrete_sequence=["#534AB7","#457B9D","#1D9E75","#BA7517","#888780"]
        )
        fig.update_layout(height=300, margin=dict(t=10,b=10), paper_bgcolor="#1E1E2E")
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        col1, col2 = st.columns([2,1])
        with col1:
            st.markdown("""
            **Dissertação de Felipe Rocha — UNIFESP (2021)**

            Requisitos funcionais de um simulador de bomba de infusão de insulina
            de baixo custo, escritos no padrão **Volere Snow Cards**.

            Avaliados pelo **Prof. Dr. Luiz Eduardo Galvão Martins** (orientador
            original) como requisitos sem problemas de qualidade.

            **Relevância:** Dataset de controle para medir especificidade dos modelos.
            Sistema de saúde crítico — domínio diferente do PROMISE NFR.
            """)
        with col2:
            st.metric("Total requisitos", "26")
            st.metric("Padrão", "Volere")
            st.metric("Avaliador", "Prof. Dr. Luiz")
            st.metric("Problemas no gabarito", "0")

        requisitos_bomba = [
            {"Nº":"1","Descrição":"Ligar o equipamento"},
            {"Nº":"2","Descrição":"Desligar o equipamento"},
            {"Nº":"3","Descrição":"Ajustar a hora"},
            {"Nº":"4.1","Descrição":"Iniciar a infusão basal"},
            {"Nº":"4.2","Descrição":"Pausar a infusão basal"},
            {"Nº":"4.3","Descrição":"Parar infusão basal"},
            {"Nº":"5","Descrição":"Configurar e iniciar o basal temporário"},
            {"Nº":"6.1","Descrição":"Iniciar infusão bolus padrão"},
            {"Nº":"6.2","Descrição":"Iniciar infusão bolus estendido"},
            {"Nº":"7","Descrição":"Cancelar a infusão bolus em andamento"},
            {"Nº":"8","Descrição":"Realizar uma microinfusão"},
            {"Nº":"9","Descrição":"Mostrar a insulina ativa no display"},
            {"Nº":"10","Descrição":"Configurar o perfil basal"},
            {"Nº":"11","Descrição":"Mostrar os níveis dos componentes"},
            {"Nº":"12.1","Descrição":"Verificar bateria"},
            {"Nº":"12.2","Descrição":"Verificar reservatório"},
            {"Nº":"12.3","Descrição":"Verificar oclusão"},
            {"Nº":"13.1","Descrição":"Preparar para troca da bateria"},
            {"Nº":"13.2","Descrição":"Preparar para troca do reservatório"},
            {"Nº":"14","Descrição":"Desativar o alarme sonoro"},
            {"Nº":"15.1","Descrição":"Ajustar a glicemia alvo"},
            {"Nº":"15.2","Descrição":"Ajustar o fator de sensibilidade"},
            {"Nº":"15.3","Descrição":"Ajustar a razão carboidrato/insulina"},
            {"Nº":"16","Descrição":"Ajustar o tempo de atuação da insulina"},
            {"Nº":"17.1","Descrição":"Ajustar a dose máxima basal (2–18 UI)"},
            {"Nº":"17.2","Descrição":"Ajustar a dose máxima bolus (10–90 UI)"},
        ]
        st.dataframe(pd.DataFrame(requisitos_bomba), use_container_width=True, hide_index=True)

# ── Rodapé ─────────────────────────────────────────────────────────────────────
st.markdown("---")
st.caption("RE-LLM Framework · UNIFESP · Mestrado em Ciência da Computação · Rafael Barbosa · 2026")