import os
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# Leer el archivo CSV
car_data = pd.read_csv('vehicles_us.csv')

# Título de la app
st.header('Análisis de vehículos')

# Botón del histograma
hist_button = st.button('Construir histograma')

if hist_button:
    st.write('Creando un histograma para el odómetro')

    fig = go.Figure(
        data=[go.Histogram(x=car_data['odometer'])]
    )

    fig.update_layout(
        title='Distribución de odómetro',
        xaxis_title='Odómetro',
        yaxis_title='Cantidad de vehículos'
    )

    st.plotly_chart(fig, use_container_width=True)

# Botón para el gráfico de dispersión
scatter_button = st.button('Construir gráfico de dispersión')

if scatter_button:
    st.write('Creando un gráfico de dispersión entre el odómetro y el precio')

    fig = go.Figure(
        data=[go.Scatter(
            x=car_data['odometer'],
            y=car_data['price'],
            mode='markers'
        )]
    )

    fig.update_layout(
        title='Odómetro vs Precio',
        xaxis_title='Odómetro',
        yaxis_title='Precio'
    )

    st.plotly_chart(fig, use_container_width=True)
