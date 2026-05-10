import streamlit as st
from datetime import datetime, timedelta

# 1. KONFIGURASJON OG STIL
st.set_page_config(page_title="JobbMatch Beta", page_icon="🚀", layout="centered")

def sett_proff_stil():
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            background-attachment: fixed;
        }
        .main .block-container {
            max-width: 600px;
            padding-top: 2rem;
        }
        [data-testid="stVerticalBlock"] > div {
            background-color: rgba(255, 255, 255, 0.7);
            backdrop-filter: blur(10px);
            padding: 1.5rem;
            border-radius: 12px;
            border: 1px solid rgba(255, 255, 255, 0.3);
            margin-bottom: 1rem;
        }
        .stButton>button {
            width: 100%;
            border-radius: 8px;
            background-color: #2c3e50;
            color: white;
            height: 3em;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

sett_proff_stil()

# 2. SIKKERHETSSYSTEM (7 dagers beta)
def sjekk_tilgang():
    if "auth" not in st.session_state:
        st.session_state["auth"] = False
    
    if not st.session_state["auth"]:
        st.markdown("<h1 style='text-align: center;'>🔒 JobbMatch Beta</h1>", unsafe_allow_html=True)
        st.write("Velkommen til lukket testperiode.")
        
        epost = st.text_input("Din e-post:")
        kode = st.text_input("Tilgangskode:", type="password")
        
        if st.button("Logg inn"):
            if kode == "Lasse2026":
                # Lagre startdato for denne sesjonen (I en fullversjon lagres dette i DB)
                if "start_tid" not in st.session_state:
                    st.session_state["start_tid"] = datetime.now()
                st.session_state["auth"] = True
                st.session_state["user"] = epost
                st.rerun()
            else:
                st.error("Feil kode.")
        return False
    return True

if sjekk_tilgang():
    # Sjekk tidsbegrensning (7 dager)
    utløp = st.session_state["start_tid"] + timedelta(days=7)
    if datetime.now() > utløp:
        st.error("Beta-perioden er utløpt. Kontakt utvikler.")
        st.stop()

    # 3. SELVE APP-INNHOLDET
    st.markdown("<h1 style='text-align: center; color: #2c3e50;'>JobbMatch Beta</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Smart matching for en enklere vei til jobb</p>", unsafe_allow_html=True)
    st.divider()

    # Brukerprofil
    with st.expander("👤 Min Profil (Innstillinger)"):
        st.write(f"Logget inn som: {st.session_state['user']}")
        begrensning = st.checkbox("Ingen tunge løft (Helsehensyn)", value=True)

    # Jobb-søk (Simulert Harstad-søk)
    st.subheader("🔍 Aktuelle jobber i Harstad")
    
    jobber = [
        {"tittel": "Kontormedarbeider", "fysisk": False, "beskrivelse": "Arkivering og kundeservice."},
        {"tittel": "Lagerarbeider", "fysisk": True, "beskrivelse": "Tunge løft og pakking."},
        {"tittel": "Butikkmedarbeider", "fysisk": False, "beskrivelse": "Kasse og kundebehandling."},
        {"tittel": "Anleggsgartner", "fysisk": True, "beskrivelse": "Steinlegging og graving."}
    ]

    for jobb in jobber:
        if begrensning and jobb["fysisk"]:
            continue # Hopper over tunge jobber
        
        with st.container():
            col1, col2 = st.columns([3, 1])
            col1.write(f"*{jobb['tittel']}*")
            if col2.button("Velg", key=jobb['tittel']):
                st.session_state["valgt_jobb"] = jobb['tittel']

    # Generer søknadstext
    if "valgt_jobb" in st.session_state:
        st.divider()
        st.subheader(f"📝 Utkast til {st.session_state['valgt_jobb']}")
        navn = st.text_input("Ditt navn:", "Navn Navnesen")
        
        tekst = f"Hei! Jeg viser til utlysningen som {st.session_state['valgt_jobb']}. " \
                f"Jeg er en lojal og pliktoppfyllende person som trives med gode rutiner..."
        
        st.text_area("Søknadstekst:", value=tekst, height=200)
        st.button("Send til min e-post")

    st.sidebar.info(f"⏳ Testperiode aktiv\nSlutter: {utløp.strftime('%d.%m %H:%M')}")
