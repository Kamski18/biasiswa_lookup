import streamlit as st
import json
from datetime import datetime

# 1. Fungsi untuk tukar tarikh String (BM) ke Objek Python
def parse_malay_date(date_str):
    bulan_dict = {
        'JANUARI': 1, 'FEBRUARI': 2, 'MAC': 3, 'APRIL': 4,
        'MEI': 5, 'JUN': 6, 'JULAI': 7, 'OGOS': 8,
        'SEPTEMBER': 9, 'OKTOBER': 10, 'NOVEMBER': 11, 'DISEMBER': 12
    }
    try:
        parts = date_str.split()
        hari = int(parts[0])
        bulan = bulan_dict.get(parts[1].upper())
        tahun = int(parts[2])
        return datetime(tahun, bulan, hari)
    except:
        return datetime(2099, 12, 31) # Jika tarikh "TBA" atau error

# 2. Load Data JSON
with open('biasiswa_online.json', 'r') as f:
    data = json.load(f)

# 3. UI Dashboard
st.set_page_config(page_title="Biasiswa Filter", page_icon="🎓")
st.title("Aku malas + penat nak cari")

# Sidebar untuk Filter
st.sidebar.header("Tetapan Filter")

# Filter 1: Carian Nama
search_query = st.sidebar.text_input("Nama Biasiwa", "")

# Filter 2: Pilih Bulan Due Date
list_bulan = [
    "Semua", "Januari", "Februari", "Mac", "April", "Mei", "Jun", 
    "Julai", "Ogos", "September", "Oktober", "November", "Disember"
]
pilihan_bulan = st.sidebar.selectbox("Due Date Sebelum Bulan:", list_bulan)

# 4. Logik Pemprosesan & Filter
filtered_data = []
idx_pilihan = list_bulan.index(pilihan_bulan)

for b in data:
    dt_obj = parse_malay_date(b['tarikh_tutup'])
    
    # Filter Nama
    match_name = search_query.lower() in b['nama_biasiswa'].lower()
    
    # Filter Bulan (Jika pilih 'Mei', dia akan tunjuk bulan 1 hingga 5)
    match_month = True
    if pilihan_bulan != "Semua":
        match_month = dt_obj.month <= idx_pilihan
    
    if match_name and match_month:
        filtered_data.append(b)

# 5. Paparan Keputusan
st.subheader(f"FOUND: {len(filtered_data)} Biasiswa")

if filtered_data:
    for b in filtered_data:
        with st.expander(f"📌 {b['nama_biasiswa']}"):
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Tarikh Tutup:** {b['tarikh_tutup']}")
            with col2:
                st.markdown(f"[MOHON]({b['link_mohon']})")
                st.markdown(f"[SEMAK]({b['link_semak']})")
else:
    st.warning("No biasiswa found!")