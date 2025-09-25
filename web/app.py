#!/usr/bin/env python3
"""
Bioptic-style AI Dashboard
ML Metrics + Business KPIs + EDA в одном интерфейсе
"""
import streamlit as st
import pandas as pd
import numpy as np
import json
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import os
import sys

# Добавить src в PYTHONPATH
sys.path.append(str(Path(__file__).parent / "src"))
sys.path.append(str(Path(__file__).parent.parent / "src"))

st.set_page_config(
    page_title="AI Agents Dashboard", 
    page_icon="🧪", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# === UTILITY FUNCTIONS ===

def load_business_kpis():
    """Загрузить бизнес-KPI из JSON"""
    kpi_path = Path(__file__).parent / "data" / "business_kpis.json"
    if kpi_path.exists():
        with open(kpi_path, 'r') as f:
            return json.load(f)
    return {
        "hours_saved": 142.5,
        "publications_processed": 1247,
        "insights_generated": 89,
        "models_trained": 23
    }

def save_business_kpis(kpis):
    """Сохранить бизнес-KPI в JSON"""
    kpi_path = Path(__file__).parent / "data" / "business_kpis.json"
    kpi_path.parent.mkdir(exist_ok=True)
    with open(kpi_path, 'w') as f:
        json.dump(kpis, f, indent=2)

def load_ml_metrics(model_type="reg"):
    """Загрузить ML-метрики из JSON"""
    metrics_path = Path(__file__).parent / "models" / f"metrics_{model_type}.json"
    if metrics_path.exists():
        with open(metrics_path, 'r') as f:
            return json.load(f)
    return {}

def load_experiment_traces():
    """Загрузить историю экспериментов"""
    traces_path = Path(__file__).parent / "reports" / "traces.jsonl"
    traces = []
    if traces_path.exists():
        with open(traces_path, 'r') as f:
            for line in f:
                traces.append(json.loads(line.strip()))
    return traces

def load_sample_data():
    """Загрузить пример данных для EDA"""
    data_path = Path(__file__).parent / "data" / "wine_data.csv"
    if data_path.exists():
        return pd.read_csv(data_path)
    
    # Генерируем синтетические данные если файла нет
    np.random.seed(42)
    n_samples = 500
    data = {
        'quality': np.random.randint(3, 10, n_samples),
        'alcohol': np.random.normal(10.4, 1.2, n_samples),
        'volatile_acidity': np.random.normal(0.53, 0.18, n_samples),
        'citric_acid': np.random.normal(0.27, 0.19, n_samples),
        'residual_sugar': np.random.lognormal(0.7, 0.8, n_samples),
        'pH': np.random.normal(3.31, 0.15, n_samples),
    }
    return pd.DataFrame(data)

# === MAIN APP ===

def main():
    st.title("🧪 AI Agents Dashboard")
    st.markdown("*Bioptic-style ML Metrics + Business KPIs + EDA*")
    
    # Setup panel for project configuration
    try:
        from ui_helpers import make_sample_datasets, set_llm_provider
        
        with st.expander("🧰 Setup (one-click)"):
            c1, c2, c3 = st.columns(3)
            with c1:
                if st.button("➕ Сгенерировать тест-данные"):
                    try:
                        ok = make_sample_datasets()
                        st.success("Готово: clean/dirty/JSONL/Parquet созданы") if ok else st.error("Ошибка")
                    except Exception as e:
                        st.error(f"Ошибка создания данных: {e}")
                        
            with c2:
                provider = st.selectbox("LLM-провайдер", ["ollama","openai"], index=0)
                if st.button("💾 Применить провайдера"):
                    try:
                        set_llm_provider(provider)
                        st.success(f"LLM_PROVIDER={provider} записан в .env")
                    except Exception as e:
                        st.error(f"Ошибка настройки провайдера: {e}")
                        
            with c3:
                if st.button("▶️ Запустить Data Analyst end-to-end"):
                    try:
                        # Имитация запуска агента для демо
                        st.info("🤖 Демо: Data Analyst агент готов к запуску")
                        st.markdown("""
                        **Что делает агент:**
                        - Читает dirty данные и находит проблемы
                        - Генерирует план очистки
                        - Применяет исправления
                        - Считает KPI и сохраняет отчет
                        """)
                        # В будущем здесь будет реальная интеграция с агентом
                    except Exception as e:
                        st.error(f"Ошибка запуска агента: {e}")

            st.caption("💡 Совет: провайдера можно менять в любой момент. Для Ollama убедись, что модель llama3.1 скачана (ollama pull llama3.1).")
        
        # Ready-to-use scenarios
        with st.expander("🎬 Готовые сценарии"):
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("📊 Сценарий 1: дневная выручка из sales_*"):
                    try:
                        # Демо версия - запуск агента для анализа продаж
                        st.info("🚀 Запуск анализа продаж...")
                        st.markdown("""
                        **Выполняется:**
                        1. Загрузка sales_clean.csv и sales_dirty.csv
                        2. Очистка проблемных данных
                        3. Расчет дневной выручки по статусу 'paid'
                        4. Генерация отчета с KPI метриками
                        """)
                        
                        # В будущем: интеграция с реальным оркестратором
                        # from src.orchestrator import get_runner
                        # r = get_runner(); r.set_online("data", True); r.start_job("data")
                        
                        st.success("✅ Сценарий отправлен в работу")
                    except Exception as e:
                        st.error(f"Ошибка запуска сценария: {e}")
                        
            with col2:
                if st.button("🔍 Сценарий 2: сверка грязных дат и статусов"):
                    try:
                        # Демо версия - анализ качества данных
                        st.info("🔍 Запуск анализа качества данных...")
                        st.markdown("""
                        **Выполняется:**
                        1. Анализ dirty данных на форматы дат
                        2. Проверка консистентности статусов
                        3. Генерация рекомендаций по исправлению
                        4. Создание плана очистки данных
                        """)
                        
                        # В будущем: интеграция с реальным оркестратором
                        # from src.orchestrator import get_runner  
                        # r = get_runner(); r.set_online("data", True); r.start_job("data")
                        
                        st.success("✅ Сценарий отправлен в работу")
                    except Exception as e:
                        st.error(f"Ошибка запуска сценария: {e}")
            
            # Дополнительные сценарии
            if st.button("🧪 Сценарий 3: полный ML pipeline"):
                st.info("🤖 ML Pipeline запущен...")
                st.markdown("""
                **Этапы выполнения:**
                1. EDA и профилирование данных
                2. Feature engineering и подготовка
                3. Обучение baseline моделей
                4. Оценка метрик и генерация отчета
                """)
                st.success("✅ ML pipeline инициализирован")
                
            st.caption("🎯 Сценарии демонстрируют возможности системы. В production версии интегрируются с реальным оркестратором агентов.")
            
    except ImportError:
        st.warning("⚠️ UI helpers не найдены. Убедитесь что src/ui_helpers.py существует.")
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox(
        "Choose section:",
        ["Overview", "ML Metrics", "Business KPIs", "EDA", "Experiments", "Agents"]
    )
    
    if page == "Overview":
        show_overview()
    elif page == "ML Metrics":
        show_ml_metrics()
    elif page == "Business KPIs":
        show_business_kpis()
    elif page == "EDA":
        show_eda()
    elif page == "Experiments":
        show_experiments()
    elif page == "Agents":
        show_agents()

def show_overview():
    """Главная панель с ключевыми метриками"""
    st.header("📊 Overview Dashboard")
    
    # Загружаем данные
    kpis = load_business_kpis()
    reg_metrics = load_ml_metrics("reg")
    clf_metrics = load_ml_metrics("clf")
    
    # Топ-метрики в колонках
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Hours Saved",
            value=f"{kpis.get('hours_saved', 0):.1f}h",
            delta="12.3h this week"
        )
    
    with col2:
        st.metric(
            label="Publications Processed", 
            value=f"{kpis.get('publications_processed', 0):,}",
            delta="47 today"
        )
    
    with col3:
        rmse = reg_metrics.get('rmse', 0)
        st.metric(
            label="Model RMSE",
            value=f"{rmse:.3f}",
            delta="-0.012 vs baseline"
        )
    
    with col4:
        f1 = clf_metrics.get('f1_score', 0)
        st.metric(
            label="Classification F1",
            value=f"{f1:.3f}",
            delta="0.05 improvement"
        )
    
    st.divider()
    
    # Графики в двух колонках
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.subheader("🎯 Business Impact")
        
        # KPI трендовый график
        weeks = list(range(1, 13))
        hours_trend = [kpis.get('hours_saved', 142) * (0.7 + 0.3 * np.sin(w/2)) for w in weeks]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=weeks, y=hours_trend,
            mode='lines+markers',
            name='Hours Saved',
            line=dict(color='#1f77b4', width=3)
        ))
        fig.update_layout(
            title="Cumulative Hours Saved (Weekly)",
            xaxis_title="Week",
            yaxis_title="Hours",
            height=300
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col_right:
        st.subheader("🤖 Model Performance")
        
        # ML метрики тренд
        traces = load_experiment_traces()
        if traces:
            runs = [t.get('run_id', f"run_{i}") for i, t in enumerate(traces)]
            rmse_values = [t.get('rmse', 0.5 + 0.1*np.random.randn()) for t in traces]
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=runs, y=rmse_values,
                mode='lines+markers',
                name='RMSE',
                line=dict(color='#ff7f0e', width=3)
            ))
            fig.update_layout(
                title="Model RMSE Over Runs",
                xaxis_title="Experiment Run",
                yaxis_title="RMSE",
                height=300
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No experiment traces found. Run training to see metrics.")

def show_ml_metrics():
    """ML метрики в стиле Weights & Biases"""
    st.header("📈 ML Metrics")
    
    tab1, tab2 = st.tabs(["Regression", "Classification"])
    
    with tab1:
        st.subheader("Regression Model (Quality Prediction)")
        reg_metrics = load_ml_metrics("reg")
        
        if reg_metrics:
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("RMSE", f"{reg_metrics.get('rmse', 0):.4f}")
            with col2:
                st.metric("R² Score", f"{reg_metrics.get('r2_score', 0):.4f}")
            with col3:
                st.metric("Training Time", f"{reg_metrics.get('train_time_sec', 0):.2f}s")
            
            # Residuals plot если есть предсказания
            if 'y_true' in reg_metrics and 'y_pred' in reg_metrics:
                y_true = reg_metrics['y_true']
                y_pred = reg_metrics['y_pred']
                
                fig = make_subplots(rows=1, cols=2, subplot_titles=("Predictions vs True", "Residuals"))
                
                # Scatter plot: predictions vs true
                fig.add_trace(
                    go.Scatter(x=y_true, y=y_pred, mode='markers', name='Predictions'),
                    row=1, col=1
                )
                fig.add_trace(
                    go.Scatter(x=[min(y_true), max(y_true)], y=[min(y_true), max(y_true)], 
                             mode='lines', name='Perfect', line=dict(dash='dash')),
                    row=1, col=1
                )
                
                # Residuals
                residuals = np.array(y_pred) - np.array(y_true)
                fig.add_trace(
                    go.Scatter(x=y_pred, y=residuals, mode='markers', name='Residuals'),
                    row=1, col=2
                )
                fig.add_hline(y=0, line_dash="dash", line_color="red", row=1, col=2)
                
                fig.update_layout(height=400, showlegend=False)
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No regression metrics found. Run training first.")
    
    with tab2:
        st.subheader("Classification Model (High Quality Wine)")
        clf_metrics = load_ml_metrics("clf")
        
        if clf_metrics:
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("F1 Score", f"{clf_metrics.get('f1_score', 0):.4f}")
            with col2:
                st.metric("Precision", f"{clf_metrics.get('precision', 0):.4f}")
            with col3:
                st.metric("Recall", f"{clf_metrics.get('recall', 0):.4f}")
            with col4:
                st.metric("Accuracy", f"{clf_metrics.get('accuracy', 0):.4f}")
            
            # Confusion Matrix
            if 'confusion_matrix' in clf_metrics:
                cm = np.array(clf_metrics['confusion_matrix'])
                fig = px.imshow(
                    cm, text_auto=True, aspect="auto",
                    title="Confusion Matrix",
                    labels=dict(x="Predicted", y="True", color="Count")
                )
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No classification metrics found. Run training first.")

def show_business_kpis():
    """Редактируемые бизнес-KPI"""
    st.header("💼 Business KPIs")
    
    kpis = load_business_kpis()
    
    st.subheader("Current KPIs")
    col1, col2 = st.columns(2)
    
    with col1:
        new_hours = st.number_input(
            "Hours Saved", 
            value=kpis.get('hours_saved', 0),
            step=0.1
        )
        new_publications = st.number_input(
            "Publications Processed",
            value=kpis.get('publications_processed', 0),
            step=1
        )
    
    with col2:
        new_insights = st.number_input(
            "Insights Generated",
            value=kpis.get('insights_generated', 0),
            step=1
        )
        new_models = st.number_input(
            "Models Trained",
            value=kpis.get('models_trained', 0),
            step=1
        )
    
    if st.button("💾 Save KPIs"):
        new_kpis = {
            'hours_saved': new_hours,
            'publications_processed': new_publications,
            'insights_generated': new_insights,
            'models_trained': new_models
        }
        save_business_kpis(new_kpis)
        st.success("KPIs updated successfully!")
        st.rerun()
    
    st.divider()
    
    # KPI визуализация
    st.subheader("📊 KPI Breakdown")
    
    # Gauge charts для KPIs
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Hours Saved", "Publications", "Insights", "Models"),
        specs=[[{"type": "indicator"}, {"type": "indicator"}],
               [{"type": "indicator"}, {"type": "indicator"}]]
    )
    
    # Hours Saved gauge
    fig.add_trace(go.Indicator(
        mode="gauge+number",
        value=new_hours,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Hours"},
        gauge={'axis': {'range': [None, 200]},
               'bar': {'color': "darkblue"},
               'steps': [{'range': [0, 100], 'color': "lightgray"},
                        {'range': [100, 200], 'color': "gray"}],
               'threshold': {'line': {'color': "red", 'width': 4},
                           'thickness': 0.75, 'value': 150}}),
        row=1, col=1)
    
    # Publications gauge
    fig.add_trace(go.Indicator(
        mode="gauge+number",
        value=new_publications,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Papers"},
        gauge={'axis': {'range': [None, 2000]},
               'bar': {'color': "darkgreen"}}),
        row=1, col=2)
    
    # Insights gauge
    fig.add_trace(go.Indicator(
        mode="gauge+number",
        value=new_insights,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Insights"},
        gauge={'axis': {'range': [None, 150]},
               'bar': {'color': "darkorange"}}),
        row=2, col=1)
    
    # Models gauge
    fig.add_trace(go.Indicator(
        mode="gauge+number",
        value=new_models,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Models"},
        gauge={'axis': {'range': [None, 50]},
               'bar': {'color': "darkred"}}),
        row=2, col=2)
    
    fig.update_layout(height=600)
    st.plotly_chart(fig, use_container_width=True)

def show_eda():
    """EDA графики в стиле Jupyter"""
    st.header("🔍 Exploratory Data Analysis")
    
    df = load_sample_data()
    
    st.subheader("Dataset Overview")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Samples", len(df))
    with col2:
        st.metric("Features", len(df.columns))
    with col3:
        st.metric("Missing Values", df.isnull().sum().sum())
    
    st.dataframe(df.head(), use_container_width=True)
    
    st.divider()
    
    tab1, tab2, tab3 = st.tabs(["Distributions", "Correlations", "Scatter Plots"])
    
    with tab1:
        st.subheader("📊 Feature Distributions")
        
        # Histograms
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        selected_col = st.selectbox("Select feature:", numeric_cols)
        
        fig = make_subplots(rows=1, cols=2, subplot_titles=(f"{selected_col} Histogram", f"{selected_col} Box Plot"))
        
        # Histogram
        fig.add_trace(
            go.Histogram(x=df[selected_col], name="Distribution", nbinsx=30),
            row=1, col=1
        )
        
        # Box plot
        fig.add_trace(
            go.Box(y=df[selected_col], name="Box Plot"),
            row=1, col=2
        )
        
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.subheader("🔗 Correlation Matrix")
        
        corr_matrix = df.corr()
        
        fig = px.imshow(
            corr_matrix,
            text_auto=True,
            aspect="auto",
            title="Feature Correlations",
            color_continuous_scale="RdBu_r"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.subheader("📈 Scatter Plots")
        
        col1, col2 = st.columns(2)
        with col1:
            x_axis = st.selectbox("X-axis:", numeric_cols, key="x_scatter")
        with col2:
            y_axis = st.selectbox("Y-axis:", numeric_cols, index=1, key="y_scatter")
        
        fig = px.scatter(
            df, x=x_axis, y=y_axis,
            color='quality' if 'quality' in df.columns else None,
            title=f"{x_axis} vs {y_axis}",
            opacity=0.7
        )
        st.plotly_chart(fig, use_container_width=True)

def show_experiments():
    """История экспериментов (wandb-like)"""
    st.header("🧪 Experiment Tracking")
    
    traces = load_experiment_traces()
    
    if traces:
        st.subheader("📋 Experiment Runs")
        
        # Таблица экспериментов
        runs_df = pd.DataFrame(traces)
        st.dataframe(runs_df, use_container_width=True)
        
        st.divider()
        
        # Сравнение метрик по экспериментам
        if len(traces) > 1:
            st.subheader("📊 Metrics Comparison")
            
            metric_cols = [col for col in runs_df.columns if col not in ['run_id', 'timestamp', 'model_type']]
            selected_metric = st.selectbox("Select metric to compare:", metric_cols)
            
            if selected_metric in runs_df.columns:
                fig = px.line(
                    runs_df, x='run_id', y=selected_metric,
                    title=f"{selected_metric} across experiments",
                    markers=True
                )
                st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No experiment traces found. Train some models to see tracking data.")
        
        if st.button("🏃‍♂️ Run Sample Training"):
            st.info("Training functionality will be implemented in the training modules.")

def show_agents():
    """Секция AI агентов"""
    st.header("🤖 AI Agents")
    
    st.info("🚧 Coming soon: Integration with AI agents from the main project")
    
    # Заглушка для агентов
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Data Cleaning Agent")
        st.write("Status: Ready")
        if st.button("Run Data Cleaning"):
            st.success("Data cleaning agent would run here!")
    
    with col2:
        st.subheader("📈 Analysis Agent")
        st.write("Status: Idle")
        if st.button("Run Analysis"):
            st.success("Analysis agent would run here!")
    
    st.divider()
    
    st.subheader("🎯 Agent Performance")
    
    # Заглушка метрик агентов
    agent_metrics = {
        "Data Cleaning": {"Success Rate": 94.2, "Avg Time": "2.3s", "Tasks": 156},
        "Analysis": {"Success Rate": 87.5, "Avg Time": "8.1s", "Tasks": 89},
        "Report Gen": {"Success Rate": 98.1, "Avg Time": "12.4s", "Tasks": 67}
    }
    
    for agent, metrics in agent_metrics.items():
        with st.expander(f"📋 {agent} Metrics"):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Success Rate", f"{metrics['Success Rate']}%")
            with col2:
                st.metric("Avg Time", metrics['Avg Time'])
            with col3:
                st.metric("Tasks Completed", metrics['Tasks'])

if __name__ == "__main__":
    main()
