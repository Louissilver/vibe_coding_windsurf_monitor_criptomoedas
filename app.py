import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import requests
import time
import pygame
import numpy as np
from datetime import datetime, timedelta
import json

# Configuração da página
st.set_page_config(
    page_title="Monitor de Criptomoedas",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inicializar pygame para alertas sonoros
pygame.mixer.init()

class BinanceAPI:
    def __init__(self):
        self.base_url = "https://api.binance.com/api/v3"
    
    def get_price(self, symbol):
        """Obtém o preço atual de uma criptomoeda"""
        try:
            url = f"{self.base_url}/ticker/price"
            params = {"symbol": symbol}
            response = requests.get(url, params=params)
            data = response.json()
            return float(data['price'])
        except Exception as e:
            st.error(f"Erro ao obter preço de {symbol}: {e}")
            return None
    
    def get_klines(self, symbol, interval="1m", limit=100):
        """Obtém dados de velas para gráfico"""
        try:
            url = f"{self.base_url}/klines"
            params = {
                "symbol": symbol,
                "interval": interval,
                "limit": limit
            }
            response = requests.get(url, params=params)
            data = response.json()
            
            df = pd.DataFrame(data, columns=[
                'timestamp', 'open', 'high', 'low', 'close', 'volume',
                'close_time', 'quote_asset_volume', 'number_of_trades',
                'taker_buy_base_asset_volume', 'taker_buy_quote_asset_volume', 'ignore'
            ])
            
            # Converter para tipos apropriados
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            for col in ['open', 'high', 'low', 'close', 'volume']:
                df[col] = df[col].astype(float)
            
            return df
        except Exception as e:
            st.error(f"Erro ao obter dados de velas de {symbol}: {e}")
            return None
    
    def get_24h_stats(self, symbol):
        """Obtém estatísticas de 24h"""
        try:
            url = f"{self.base_url}/ticker/24hr"
            params = {"symbol": symbol}
            response = requests.get(url, params=params)
            data = response.json()
            return {
                'price_change': float(data['priceChange']),
                'price_change_percent': float(data['priceChangePercent']),
                'high_price': float(data['highPrice']),
                'low_price': float(data['lowPrice']),
                'volume': float(data['volume'])
            }
        except Exception as e:
            st.error(f"Erro ao obter estatísticas de {symbol}: {e}")
            return None

def play_alert_sound():
    """Reproduz som de alerta"""
    try:
        # Criar um som simples usando numpy
        duration = 0.5  # segundos
        sample_rate = 44100
        frequency = 800  # Hz
        
        frames = int(duration * sample_rate)
        arr = np.zeros(frames)
        
        for i in range(frames):
            arr[i] = np.sin(2 * np.pi * frequency * i / sample_rate)
        
        # Normalizar e converter para int16
        arr = (arr * 32767).astype(np.int16)
        
        # Criar array estéreo
        stereo_arr = np.zeros((frames, 2), dtype=np.int16)
        stereo_arr[:, 0] = arr
        stereo_arr[:, 1] = arr
        
        sound = pygame.sndarray.make_sound(stereo_arr)
        sound.play()
        
    except Exception as e:
        st.warning(f"Não foi possível reproduzir o som de alerta: {e}")

def create_candlestick_chart(df, symbol):
    """Cria gráfico de velas"""
    fig = go.Figure(data=go.Candlestick(
        x=df['timestamp'],
        open=df['open'],
        high=df['high'],
        low=df['low'],
        close=df['close'],
        name=symbol
    ))
    
    fig.update_layout(
        title=f"Gráfico de Velas - {symbol}",
        xaxis_title="Tempo",
        yaxis_title="Preço (USDT)",
        template="plotly_dark",
        height=400
    )
    
    return fig

def main():
    st.title("📈 Monitor de Criptomoedas em Tempo Real")
    st.markdown("---")
    
    # Inicializar API da Binance
    binance = BinanceAPI()
    
    # Sidebar para configurações
    st.sidebar.header("⚙️ Configurações")
    
    # Lista de criptomoedas populares
    popular_cryptos = [
        "BTCUSDT", "ETHUSDT", "BNBUSDT", "ADAUSDT", "XRPUSDT",
        "SOLUSDT", "DOTUSDT", "DOGEUSDT", "AVAXUSDT", "MATICUSDT"
    ]
    
    # Seleção de criptomoedas
    selected_cryptos = st.sidebar.multiselect(
        "Selecione as criptomoedas para monitorar:",
        popular_cryptos,
        default=["BTCUSDT", "ETHUSDT"]
    )
    
    # Configuração de alertas
    st.sidebar.subheader("🔔 Configurar Alertas")
    alerts = {}
    
    for crypto in selected_cryptos:
        st.sidebar.write(f"**{crypto}**")
        col1, col2 = st.sidebar.columns(2)
        with col1:
            alerts[crypto] = {
                'min': st.number_input(f"Preço mín. {crypto}", min_value=0.0, value=0.0, key=f"min_{crypto}"),
                'max': st.number_input(f"Preço máx. {crypto}", min_value=0.0, value=999999.0, key=f"max_{crypto}")
            }
    
    # Intervalo de atualização
    refresh_interval = st.sidebar.selectbox(
        "Intervalo de atualização:",
        [5, 10, 30, 60],
        index=1
    )
    
    # Auto-refresh
    auto_refresh = st.sidebar.checkbox("Atualização automática", value=True)
    
    if auto_refresh:
        time.sleep(refresh_interval)
        st.rerun()
    
    # Botão de atualização manual
    if st.sidebar.button("🔄 Atualizar Agora"):
        st.rerun()
    
    # Área principal
    if not selected_cryptos:
        st.warning("⚠️ Selecione pelo menos uma criptomoeda para monitorar.")
        return
    
    # Container para métricas
    metrics_container = st.container()
    
    with metrics_container:
        st.subheader("💰 Preços Atuais")
        
        # Criar colunas para as métricas
        cols = st.columns(len(selected_cryptos))
        
        for i, crypto in enumerate(selected_cryptos):
            with cols[i]:
                # Obter preço atual
                current_price = binance.get_price(crypto)
                
                if current_price:
                    # Obter estatísticas de 24h
                    stats = binance.get_24h_stats(crypto)
                    
                    if stats:
                        change_percent = stats['price_change_percent']
                        delta_color = "normal" if change_percent >= 0 else "inverse"
                        
                        st.metric(
                            label=crypto.replace("USDT", ""),
                            value=f"${current_price:,.4f}",
                            delta=f"{change_percent:+.2f}%",
                            delta_color=delta_color
                        )
                        
                        # Verificar alertas
                        if crypto in alerts:
                            min_price = alerts[crypto]['min']
                            max_price = alerts[crypto]['max']
                            
                            if min_price > 0 and current_price <= min_price:
                                st.error(f"🚨 {crypto}: Preço abaixo do limite mínimo!")
                                play_alert_sound()
                            elif max_price < 999999 and current_price >= max_price:
                                st.error(f"🚨 {crypto}: Preço acima do limite máximo!")
                                play_alert_sound()
                    else:
                        st.metric(
                            label=crypto.replace("USDT", ""),
                            value=f"${current_price:,.4f}"
                        )
                else:
                    st.error(f"Erro ao carregar {crypto}")
    
    st.markdown("---")
    
    # Gráficos de velas
    st.subheader("📊 Gráficos de Velas")
    
    # Seletor de intervalo para gráficos
    chart_interval = st.selectbox(
        "Intervalo do gráfico:",
        ["1m", "5m", "15m", "1h", "4h", "1d"],
        index=2
    )
    
    # Criar gráficos para cada criptomoeda selecionada
    for crypto in selected_cryptos:
        st.write(f"### {crypto}")
        
        # Obter dados de velas
        klines_data = binance.get_klines(crypto, interval=chart_interval, limit=100)
        
        if klines_data is not None and not klines_data.empty:
            # Criar gráfico
            fig = create_candlestick_chart(klines_data, crypto)
            st.plotly_chart(fig, use_container_width=True)
            
            # Mostrar estatísticas adicionais
            col1, col2, col3, col4 = st.columns(4)
            
            stats = binance.get_24h_stats(crypto)
            if stats:
                with col1:
                    st.metric("Máxima 24h", f"${stats['high_price']:,.4f}")
                with col2:
                    st.metric("Mínima 24h", f"${stats['low_price']:,.4f}")
                with col3:
                    st.metric("Volume 24h", f"{stats['volume']:,.0f}")
                with col4:
                    st.metric("Variação 24h", f"{stats['price_change']:+,.4f}")
        else:
            st.error(f"Não foi possível carregar dados de gráfico para {crypto}")
        
        st.markdown("---")
    
    # Rodapé
    st.markdown(
        """
        <div style='text-align: center; color: #666; padding: 20px;'>
            💡 Dados fornecidos pela API da Binance | Atualização automática ativa
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
