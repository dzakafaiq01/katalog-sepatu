import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="NEXORA SPORT", layout="wide")

# STYLE
st.markdown("""
<style>
body {
    background-color: #0e0e0e;
    color: white;
    font-family: 'Poppins', sans-serif;
}
.stApp {
    background-color: #0e0e0e;
}
h1, h2, h3 {
    color: white;
}
</style>
""", unsafe_allow_html=True)

# NAVBAR
st.markdown("""
<div style="
    background-color: black;
    padding: 15px;
    display: flex;
    justify-content: space-between;
    align-items: center;
">
    <div style="color: white; font-size: 24px; font-weight: bold;">
        NEXORA SPORT
    </div>
    <div style="color: white;">
        Home &nbsp;&nbsp; New Arrival &nbsp;&nbsp; Brand &nbsp;&nbsp; Kategori
    </div>
</div>
""", unsafe_allow_html=True)

# SEARCH
col1, col2 = st.columns([3,1])
with col1:
    st.markdown("### 👟 Nexora Sport")
with col2:
    search = st.text_input("", placeholder="Search for products")

# BANNER
if os.path.exists("images/Banner.jpg"):
    st.image("images/Banner.jpg", use_container_width=True)
else:
    st.warning("Banner tidak ditemukan")

st.divider()

try:
    if os.path.exists("data_sepatu.csv"):
        df = pd.read_csv("data_sepatu.csv")

        # FIX HARGA
        df['harga'] = df['harga'].astype(str).str.replace("Rp", "").str.replace(".", "").str.strip()
        df['harga'] = df['harga'].astype(int)

        df = df.dropna(subset=['foto'])

        # SEARCH
        if search:
            df = df[df['nama'].str.contains(search, case=False)]

        # FILTER KATEGORI
        kategori_list = df['kategori'].unique()
        pilih_kategori = st.selectbox("Pilih Kategori", ["Semua"] + list(kategori_list))
        if pilih_kategori != "Semua":
            df = df[df['kategori'] == pilih_kategori]

        # FILTER BRAND
        brand_list = df['brand'].unique()
        pilih_brand = st.selectbox("Pilih Brand", ["Semua"] + list(brand_list))
        if pilih_brand != "Semua":
            df = df[df['brand'] == pilih_brand]

        # FILTER HARGA
        harga_min = int(df['harga'].min())
        harga_max = int(df['harga'].max())
        range_harga = st.slider("Filter Harga", harga_min, harga_max, (harga_min, harga_max))
        df = df[(df['harga'] >= range_harga[0]) & (df['harga'] <= range_harga[1])]

        st.divider()

        cols = st.columns(4)

        for index, row in df.reset_index().iterrows():

            folder = "images"
            nama_file = str(row['foto']).strip()
            path_gambar = os.path.join(folder, nama_file)

            with cols[index % 4]:
                if os.path.exists(path_gambar):
                    st.image(path_gambar, use_container_width=True)
                    st.subheader(row['nama'])

                    # Info singkat pengganti deskripsi
                    st.caption(f"{row['brand']} • {row['kategori']}")

                    st.markdown(f"### Rp {row['harga']:,}")

                    # STATUS
                    status = row.get('status', 'Tersedia')
                    if status == "Tersedia":
                        st.success("Tersedia")
                    elif status == "Habis":
                        st.error("Habis")
                    elif status == "Diskon":
                        st.warning("🔥 Diskon")
                    else:
                        st.info(status)

                    # DETAIL
                    with st.expander("Lihat Detail 👇"):
                        st.write(f"**Brand:** {row['brand']}")
                        st.write(f"**Kategori:** {row['kategori']}")
                        st.write(f"**Status:** {status}")
                        st.write("⭐ 4.8 / 5")

                        no_hp = "6288238356610"
                        pesan = f"Saya ingin membeli {row['nama']}"
                        link = f"https://wa.me/{no_hp}?text={pesan.replace(' ', '%20')}"

                        st.link_button("🛒 Beli Sekarang", link)

                else:
                    st.error(f"Gambar tidak ditemukan: {path_gambar}")

    else:
        st.error("File 'data_sepatu.csv' tidak ditemukan!")

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")

# FOOTER
st.write("")
st.divider()
st.subheader("📍 Hubungi Kami")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **Alamat Toko:**  
    Jl. Sport Center No. 45  
    Indonesia
    """)

with col2:
    no_hp = "6288238356610"
    pesan = "Halo, saya tertarik membeli sepatu di Nexora Sport."
    link = f"https://wa.me/{no_hp}?text={pesan.replace(' ', '%20')}"

    st.link_button("📱 Pesan via WhatsApp", link)

st.caption("© 2026 Nexora Sport")