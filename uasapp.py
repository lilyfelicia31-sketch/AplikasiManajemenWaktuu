import streamlit as st

st.set_page_config(page_title="Rasi Bintang", page_icon="✨", layout="wide")

# ------------------------------------------------------------
# DATA RASI BINTANG
# ------------------------------------------------------------
CONSTELLATIONS = {
    "Orion": {
        "latin": "Orion",
        "singkatan": "Ori",
        "belahan": "Kedua Belahan",
        "musim": "Musim Dingin",
        "mitologi": "Diambil dari nama pemburu raksasa dalam mitologi Yunani yang dibunuh oleh sengatan kalajengking (Scorpius) dan ditempatkan di langit oleh para dewa.",
        "fakta": "Rasi ini memuat Nebula Orion dan tiga bintang sejajar yang membentuk 'Sabuk Orion'.",
        "bintang_utama": ["Betelgeuse", "Rigel", "Bellatrix"],
    },
    "Ursa Major": {
        "latin": "Ursa Major",
        "singkatan": "UMa",
        "belahan": "Utara",
        "musim": "Musim Semi",
        "mitologi": "Melambangkan Callisto, nimfa yang diubah menjadi beruang besar oleh Zeus.",
        "fakta": "Memuat asterisme terkenal 'Big Dipper' (Biduk Besar).",
        "bintang_utama": ["Dubhe", "Merak", "Alioth"],
    },
    "Ursa Minor": {
        "latin": "Ursa Minor",
        "singkatan": "UMi",
        "belahan": "Utara",
        "musim": "Sepanjang Tahun",
        "mitologi": "Diasosiasikan dengan Arcas, putra Callisto, yang diubah menjadi beruang kecil.",
        "fakta": "Memuat Polaris, Bintang Utara yang menjadi acuan arah navigasi.",
        "bintang_utama": ["Polaris"],
    },
    "Cassiopeia": {
        "latin": "Cassiopeia",
        "singkatan": "Cas",
        "belahan": "Utara",
        "musim": "Musim Gugur",
        "mitologi": "Melambangkan Ratu Cassiopeia yang sombong, dihukum diikat ke kursi di langit.",
        "fakta": "Berbentuk menyerupai huruf W yang khas.",
        "bintang_utama": ["Schedar"],
    },
    "Leo": {
        "latin": "Leo",
        "singkatan": "Leo",
        "belahan": "Utara",
        "musim": "Musim Semi",
        "mitologi": "Melambangkan Singa Nemea yang dibunuh Heracles dalam salah satu dari 12 tugasnya.",
        "fakta": "Salah satu dari 12 rasi zodiak, rumah bagi hujan meteor Leonid.",
        "bintang_utama": ["Regulus"],
    },
    "Scorpius": {
        "latin": "Scorpius",
        "singkatan": "Sco",
        "belahan": "Selatan",
        "musim": "Musim Panas",
        "mitologi": "Kalajengking yang membunuh Orion, ditempatkan berseberangan dengannya di langit.",
        "fakta": "Bintang utamanya, Antares, berwarna merah dan sering disalahartikan sebagai Mars.",
        "bintang_utama": ["Antares"],
    },
    "Taurus": {
        "latin": "Taurus",
        "singkatan": "Tau",
        "belahan": "Utara",
        "musim": "Musim Dingin",
        "mitologi": "Melambangkan Zeus yang menjelma menjadi banteng putih untuk menculik Europa.",
        "fakta": "Memuat gugus bintang Pleiades dan Nebula Kepiting.",
        "bintang_utama": ["Aldebaran"],
    },
    "Canis Major": {
        "latin": "Canis Major",
        "singkatan": "CMa",
        "belahan": "Selatan",
        "musim": "Musim Dingin",
        "mitologi": "Salah satu dari dua anjing pemburu milik Orion.",
        "fakta": "Memuat Sirius, bintang paling terang di langit malam.",
        "bintang_utama": ["Sirius"],
    },
    "Cygnus": {
        "latin": "Cygnus",
        "singkatan": "Cyg",
        "belahan": "Utara",
        "musim": "Musim Panas",
        "mitologi": "Melambangkan Zeus yang menyamar sebagai angsa.",
        "fakta": "Dikenal sebagai 'Salib Utara' karena polanya menyerupai salib.",
        "bintang_utama": ["Deneb"],
    },
    "Crux": {
        "latin": "Crux",
        "singkatan": "Cru",
        "belahan": "Selatan",
        "musim": "Musim Gugur",
        "mitologi": "Tidak punya mitologi Yunani klasik, dikenali oleh pelaut Eropa era penjelajahan.",
        "fakta": "Rasi terkecil dari 88 rasi resmi, tampil di bendera beberapa negara.",
        "bintang_utama": ["Acrux"],
    },
}

# ------------------------------------------------------------
# TAMPILAN
# ------------------------------------------------------------
st.title("✨ Rasi Bintang")
st.caption(f"Menampilkan {len(CONSTELLATIONS)} rasi bintang.")

col1, col2 = st.columns(2)
belahan_filter = col1.selectbox("Filter Belahan Langit", ["Semua"] + sorted(set(c["belahan"] for c in CONSTELLATIONS.values())))
musim_filter = col2.selectbox("Filter Musim", ["Semua"] + sorted(set(c["musim"] for c in CONSTELLATIONS.values())))

cari = st.text_input("🔍 Cari nama rasi bintang")

# Filter data
hasil = {}
for nama, c in CONSTELLATIONS.items():
    if belahan_filter != "Semua" and c["belahan"] != belahan_filter:
        continue
    if musim_filter != "Semua" and c["musim"] != musim_filter:
        continue
    if cari and cari.lower() not in nama.lower():
        continue
    hasil[nama] = c

st.markdown(f"**{len(hasil)} rasi ditemukan**")

for nama, c in hasil.items():
    with st.expander(f"{nama} ({c['singkatan']})"):
        st.write(f"**Nama Latin:** {c['latin']}")
        st.write(f"**Belahan Langit:** {c['belahan']}  |  **Musim Terbaik:** {c['musim']}")
        st.write(f"**Mitologi:** {c['mitologi']}")
        st.write(f"**Fakta Menarik:** {c['fakta']}")
        st.write(f"**Bintang Utama:** {', '.join(c['bintang_utama'])}")