import streamlit as st
import yfinance as yf
import feedparser
from datetime import datetime

st.set_page_config(page_title="Silver FED Indicator", layout="wide")
st.title("Silver FED Indicator")
st.caption("Datos gratuitos. Señal orientativa, no asesoramiento financiero.")

def precios(simbolo):
    datos = yf.download(simbolo, period="6mo", interval="1d",
                        auto_adjust=False, progress=False)
    if datos.empty:
        return None, None, None
    cierre = datos["Close"].dropna()
    cierre = cierre.squeeze()
    return float(cierre.iloc[-1]), float(cierre.iloc[0]), cierre

plata, plata_inicio, serie_plata = precios("SI=F")
dolar, dolar_inicio, serie_dolar = precios("DX-Y.NYB")

if plata is None or dolar is None:
    st.error("No se han podido descargar los datos. Intenta recargar en unos minutos.")
    st.stop()

cambio_plata = (plata / plata_inicio - 1) * 100
cambio_dolar = (dolar / dolar_inicio - 1) * 100

puntuacion = 0
if cambio_plata > 3:
    puntuacion += 25
elif cambio_plata < -3:
    puntuacion -= 25
if cambio_dolar < -1:
    puntuacion += 20
elif cambio_dolar > 1:
    puntuacion -= 20

if puntuacion >= 35:
    señal = "ALCISTA"
elif puntuacion <= -35:
    señal = "BAJISTA"
else:
    señal = "NEUTRAL"

st.metric("Plata", f"{plata:.2f} USD/onza", f"{cambio_plata:.2f}%")
st.metric("Índice del dólar", f"{dolar:.2f}", f"{cambio_dolar:.2f}%")

st.divider()
st.subheader(f"Señal: {señal}")
st.write(f"Puntuación actual: **{puntuacion}/100**")
st.line_chart({"Plata": serie_plata, "Dólar": serie_dolar})

st.subheader("Comunicados recientes de la FED")
rss = feedparser.parse("https://www.federalreserve.gov/feeds/press_all.xml")
for entrada in rss.entries[:5]:
    st.write(f"**{entrada.title}**")
    st.caption(entrada.get("published", "Fecha no disponible"))
    st.write(entrada.link)

st.caption("Actualizado: " + datetime.now().strftime("%d/%m/%Y %H:%M"))

    st.write(f"**{entrada.title}**")
    st.caption(entrada.get("published", "Fecha no disponible"))
    st.write(entrada.link)

st.caption("Actualizado: " + datetime.now().strftime("%d/%m/%Y %H:%M"))
