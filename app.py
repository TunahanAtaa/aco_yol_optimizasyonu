import streamlit as st
import googlemaps
import numpy as np
import matplotlib.pyplot as plt
import folium
from streamlit.components.v1 import html

# --------------------------------------------------
# STREAMLIT BAŞLIK
# --------------------------------------------------
st.set_page_config(page_title="ACO Yol Optimizasyonu", layout="wide")
st.title("🐜 Karınca Kolonisi Algoritması ile Yol Optimizasyonu")
st.write("Senaryo 0 – Isparta kırsalında aşılama yapan sağlık ekibi")

# --------------------------------------------------
# GOOGLE MAPS API
# --------------------------------------------------
try:
    API_KEY = st.secrets["GOOGLE_MAPS_API_KEY"]
    gmaps = googlemaps.Client(key=API_KEY)
    st.success("Google Maps API bağlandı ✅")
except Exception as e:
    st.error("Google Maps API bağlanamadı ❌")
    st.stop()

# --------------------------------------------------
# SENARYO 0 – LOKASYONLAR
# --------------------------------------------------
locations = [
    "Isparta Merkez, Isparta, Turkey",
    "Yakaören Köyü, Merkez, Isparta, Turkey",
    "Direkli Köyü, Merkez, Isparta, Turkey",
    "Kuleönü Köyü, Merkez, Isparta, Turkey",
    "Bağkonak Köyü, Eğirdir, Isparta, Turkey",
    "Sarıidris Köyü, Eğirdir, Isparta, Turkey",
    "Gelincik Köyü, Keçiborlu, Isparta, Turkey",
    "Kılıç Köyü, Keçiborlu, Isparta, Turkey",
    "Büyükgökçeli Köyü, Yalvaç, Isparta, Turkey",
    "Körküler Köyü, Yalvaç, Isparta, Turkey",
    "Gökçe Köyü, Senirkent, Isparta, Turkey",
    "Uluğbey Köyü, Senirkent, Isparta, Turkey",
    "Yenice Köyü, Atabey, Isparta, Turkey",
    "Pembeli Köyü, Atabey, Isparta, Turkey"
]

st.write(f"Toplam lokasyon sayısı: **{len(locations)}**")

# --------------------------------------------------
# PARAMETRE SLIDER'LARI
# --------------------------------------------------
st.header("⚙️ ACO Parametreleri")

col1, col2, col3 = st.columns(3)

with col1:
    n_ants = st.slider("Karınca Sayısı", 10, 100, 40, 5)
    n_iters = st.slider("İterasyon Sayısı", 50, 500, 150, 25)

with col2:
    alpha = st.slider("Alpha (Feromon Etkisi)", 0.5, 5.0, 1.0, 0.1)
    beta = st.slider("Beta (Mesafe Etkisi)", 0.5, 5.0, 3.0, 0.1)

with col3:
    rho = st.slider("Buharlaşma Oranı (Rho)", 0.1, 0.9, 0.5, 0.05)

# --------------------------------------------------
# MESAFE MATRİSİ (GOOGLE MAPS)
# --------------------------------------------------
def distance_matrix_km(gmaps, locations):
    n = len(locations)
    mat = np.zeros((n, n))

    for i in range(n):
        result = gmaps.distance_matrix(
            origins=[locations[i]],
            destinations=locations,
            mode="driving",
            language="tr",
            units="metric"
        )
        elements = result["rows"][0]["elements"]

        for j, el in enumerate(elements):
            if i == j:
                mat[i][j] = 0
            elif el["status"] == "OK":
                mat[i][j] = el["distance"]["value"] / 1000  # km
            else:
                mat[i][j] = 1e9  # ulaşılamayan yol

    return mat

# --------------------------------------------------
# ACO ALGORİTMASI
# --------------------------------------------------
def aco_tsp(dist, n_ants, n_iters, alpha, beta, rho):
    n = len(dist)
    pheromone = np.ones((n, n))
    heuristic = np.zeros((n, n))

    for i in range(n):
        for j in range(n):
            if i != j and dist[i][j] > 0:
                heuristic[i][j] = 1 / dist[i][j]

    best_route = None
    best_length = float("inf")
    history = []

    for _ in range(n_iters):
        routes = []
        lengths = []

        for _ in range(n_ants):
            visited = [0]
            current = 0

            while len(visited) < n:
                probs = []
                candidates = []

                for j in range(n):
                    if j not in visited:
                        p = (pheromone[current][j] ** alpha) * (heuristic[current][j] ** beta)
                        probs.append(p)
                        candidates.append(j)

                probs = np.array(probs)
                probs = probs / probs.sum()
                next_city = np.random.choice(candidates, p=probs)

                visited.append(next_city)
                current = next_city

            visited.append(0)
            length = sum(dist[visited[i]][visited[i + 1]] for i in range(len(visited) - 1))

            routes.append(visited)
            lengths.append(length)

            if length < best_length:
                best_length = length
                best_route = visited

        pheromone *= (1 - rho)

        for route, length in zip(routes, lengths):
            for i in range(len(route) - 1):
                a, b = route[i], route[i + 1]
                pheromone[a][b] += 1 / length
                pheromone[b][a] += 1 / length

        history.append(best_length)

    return best_route, best_length, history

# --------------------------------------------------
# BUTON – ALGORİTMAYI ÇALIŞTIR
# --------------------------------------------------
if st.button("🚀 Algoritmayı Çalıştır"):
    with st.spinner("Google Maps'ten mesafeler alınıyor ve ACO çalıştırılıyor..."):
        dist_matrix = distance_matrix_km(gmaps, locations)
        best_route, best_length, history = aco_tsp(
            dist_matrix, n_ants, n_iters, alpha, beta, rho
        )

    st.success("Hesaplama tamamlandı ✅")

    # --------------------------------------------------
    # SONUÇLAR
    # --------------------------------------------------
    st.subheader("📏 En Kısa Toplam Mesafe")
    st.write(f"**{best_length:.2f} km**")

    st.subheader("📍 Rota Sırası")
    route_locations = [locations[i] for i in best_route]
    for i, loc in enumerate(route_locations):
        st.write(f"{i+1}. {loc}")

    # --------------------------------------------------
    # YAKINŞAMA GRAFİĞİ
    # --------------------------------------------------
    st.subheader("📉 Yakınsama Grafiği")
    fig, ax = plt.subplots()
    ax.plot(history)
    ax.set_xlabel("İterasyon")
    ax.set_ylabel("En İyi Mesafe (km)")
    ax.set_title("ACO Yakınsaması")
    ax.grid(True)
    st.pyplot(fig)

    # --------------------------------------------------
    # HARİTA
    # --------------------------------------------------
    st.subheader("🗺️ Harita Üzerinde En Kısa Rota")

    coords = []
    for loc in locations:
        geo = gmaps.geocode(loc)[0]["geometry"]["location"]
        coords.append((geo["lat"], geo["lng"]))

    m = folium.Map(location=coords[0], zoom_start=9)

    for i, (lat, lng) in enumerate(coords):
        folium.Marker([lat, lng], popup=locations[i]).add_to(m)

    route_coords = [coords[i] for i in best_route]

    folium.PolyLine(
        route_coords,
        color="red",
        weight=5,
        opacity=0.8
    ).add_to(m)

    html(m._repr_html_(), height=600)

