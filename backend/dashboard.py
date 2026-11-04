"""
Dash Analytics Dashboard для MLOps Academy
Визуализация метрик и статистики платформы
"""

import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import requests
from datetime import datetime, timedelta
import json

# Инициализация приложения
app = dash.Dash(__name__)

# API base URL
API_BASE_URL = 'http://localhost:5001/api'

# Цветовая схема
colors = {
    'background': '#f8f9fa',
    'text': '#2c3e50',
    'primary': '#3498db',
    'success': '#27ae60',
    'warning': '#f39c12',
    'danger': '#e74c3c'
}

# ==================== CALLBACKS & DATA FETCHING ====================

def fetch_stats():
    """Получить статистику с API"""
    try:
        response = requests.get(f'{API_BASE_URL}/analytics/stats')
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return {
        'total_users': 0,
        'total_courses': 0,
        'total_enrollments': 0,
        'completed_enrollments': 0,
        'avg_progress': 0,
        'completion_rate': 0
    }


def fetch_courses_popularity():
    """Получить популярность курсов"""
    try:
        response = requests.get(f'{API_BASE_URL}/analytics/courses-popularity')
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return []


def fetch_users_by_date():
    """Получить регистрации по датам"""
    try:
        response = requests.get(f'{API_BASE_URL}/analytics/users-by-date')
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return []


# ==================== LAYOUT ====================

app.layout = html.Div([
    # Заголовок
    html.Div([
        html.H1('MLOps Academy Analytics Dashboard', style={'color': colors['text']}),
        html.P(f'Updated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}', 
               style={'color': '#7f8c8d', 'marginTop': '10px'})
    ], style={
        'padding': '30px',
        'backgroundColor': colors['primary'],
        'color': 'white',
        'textAlign': 'center',
        'marginBottom': '30px'
    }),
    
    dcc.Interval(
        id='interval-component',
        interval=30000,  # Обновлять каждые 30 секунд
        n_intervals=0
    ),
    
    # Основной контейнер
    html.Div([
        # KPI Cards
        html.Div(id='kpi-cards', style={
            'display': 'grid',
            'gridTemplateColumns': 'repeat(auto-fit, minmax(250px, 1fr))',
            'gap': '20px',
            'marginBottom': '30px'
        }),
        
        # Графики
        html.Div([
            # Регистрации по датам
            html.Div([
                dcc.Graph(id='users-by-date-graph')
            ], style={
                'backgroundColor': 'white',
                'padding': '20px',
                'borderRadius': '8px',
                'boxShadow': '0 2px 4px rgba(0,0,0,0.1)',
                'marginBottom': '20px'
            }),
            
            # Популярность курсов
            html.Div([
                dcc.Graph(id='courses-popularity-graph')
            ], style={
                'backgroundColor': 'white',
                'padding': '20px',
                'borderRadius': '8px',
                'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'
            })
        ])
    ], style={
        'maxWidth': '1400px',
        'margin': '0 auto',
        'padding': '20px',
        'backgroundColor': colors['background'],
        'minHeight': '100vh'
    })
], style={'backgroundColor': colors['background']})


# ==================== CALLBACKS ====================

@app.callback(
    [Output('kpi-cards', 'children'),
     Output('users-by-date-graph', 'figure'),
     Output('courses-popularity-graph', 'figure')],
    [Input('interval-component', 'n_intervals')]
)
def update_dashboard(n):
    """Обновить все графики и карты"""
    
    # Получить данные
    stats = fetch_stats()
    users_by_date = fetch_users_by_date()
    courses_popularity = fetch_courses_popularity()
    
    # KPI Cards
    kpi_cards = [
        create_kpi_card('Total Users', stats['total_users'], colors['primary']),
        create_kpi_card('Total Courses', stats['total_courses'], colors['success']),
        create_kpi_card('Total Enrollments', stats['total_enrollments'], colors['warning']),
        create_kpi_card('Completion Rate', f"{stats['completion_rate']:.1f}%", colors['danger']),
    ]
    
    # Users by date graph
    if users_by_date:
        df_users = pd.DataFrame(users_by_date)
        users_fig = px.line(df_users, x='date', y='count',
                           title='User Registrations Over Time',
                           markers=True,
                           labels={'date': 'Date', 'count': 'New Users'})
        users_fig.update_traces(line=dict(color=colors['primary'], width=3))
    else:
        users_fig = px.line(title='User Registrations Over Time')
    
    # Courses popularity graph
    if courses_popularity:
        df_courses = pd.DataFrame(courses_popularity)
        courses_fig = px.bar(df_courses, x='title', y='enrollments',
                            title='Course Popularity',
                            labels={'title': 'Course', 'enrollments': 'Enrollments'},
                            color='enrollments',
                            color_continuous_scale='Blues')
    else:
        courses_fig = px.bar(title='Course Popularity')
    
    return kpi_cards, users_fig, courses_fig


def create_kpi_card(title, value, color):
    """Создать KPI карту"""
    return html.Div([
        html.H3(title, style={
            'color': '#7f8c8d',
            'fontSize': '14px',
            'fontWeight': '600',
            'marginBottom': '10px',
            'textTransform': 'uppercase',
            'letterSpacing': '0.5px'
        }),
        html.H2(str(value), style={
            'color': color,
            'fontSize': '32px',
            'fontWeight': 'bold',
            'margin': '0'
        })
    ], style={
        'backgroundColor': 'white',
        'padding': '20px',
        'borderRadius': '8px',
        'boxShadow': '0 2px 4px rgba(0,0,0,0.1)',
        'borderLeft': f'4px solid {color}'
    })


if __name__ == '__main__':
    print('Starting MLOps Academy Analytics Dashboard...')
    print('Dashboard available at: http://localhost:8050')
    app.run_server(debug=True, host='0.0.0.0', port=8050)
