import streamlit as st
import pandas as pd

# --------------------------
# Definicja i inicjalizacja magazynu
# --------------------------

# Lista magazynu - dla tego prostego przykładu, przechowujemy ją jako zmienną globalną.
# UWAGA: W standardowym Streamlit, ta lista będzie resetowana przy każdej interakcji
# (np. kliknięciu przycisku), ponieważ Streamlit ponownie uruchamia skrypt od góry.
# Aby zachować stan w rzeczywistej aplikacji, użyłoby się 'st.session_state',
# ale zgodnie z prośbą, pomijamy ten krok, aby zachować maksymalną prostotę.
# Będziemy ją resetować przy każdym uruchomieniu skryptu, co jest
# typowym zachowaniem w tym scenariuszu bez session_state.

warehouse_inventory = []

# Sprawdzenie, czy lista istnieje w st.cache_data lub st.cache_resource
# To jest minimalny sposób na utrzymanie stanu bez użycia session_state,
# ale nadal może być resetowany w zależności od konfiguracji Streamlit.
# Dla tego przykładu, użyjemy funkcji do zarządzania listą i zwracania jej
# aktualnego stanu po operacji, aby uniknąć problemów z zakresem.

@st.cache_resource
def get_inventory():
    """Zwraca listę, która będzie buforowana (cached) przez Streamlit.
    Jest to prosty sposób na uniknięcie użycia st.session_state,
    zgodnie z prośbą, choć session_state byłby lepszy dla dynamicznego stanu."""
    return []

# --------------------------
# Funkcje pomocnicze
# --------------------------

def add_item(item_name):
    """Dodaje nowy towar do magazynu."""
    if item_name:
        inventory = get_inventory()
        # Dodajemy nowy towar jako słownik dla lepszej struktury
        new_id = len(inventory) + 1
        inventory.append({'ID': new_id, 'Nazwa Towaru': item_name, 'Ilość': 1})
        st.success(f"Dodano: **{item_name}**")
        # Wywołanie ponownie głównej funkcji Streamlit, aby odświeżyć interfejs
        # st.rerun() # Odświeżenie jest niepotrzebne dzięki działaniu Streamlit

def remove_item(item_id):
    """Usuwa towar o podanym ID z magazynu."""
    inventory = get_inventory()
    # Filtrujemy listę, aby usunąć element o danym ID
    initial_length = len(inventory)
    inventory[:] = [item for item in inventory if item['ID'] != item_id] # Ważne: modyfikujemy listę 'in place'
    
    if len(inventory) < initial_length:
        # Przeindeksowanie ID po usunięciu
        for i, item in enumerate(inventory):
            item['ID'] = i + 1
        st.warning(f"Usunięto towar o ID: **{item_id}**")
    else:
        st.error(f"Nie znaleziono towaru o ID: **{item_id}**")

# --------------------------
# Interfejs użytkownika Streamlit
# --------------------------

def main():
    """Główna funkcja aplikacji Streamlit."""
    
    st.set_page_config(page_title="Prosty Magazyn", layout="wide")
    st.title("🏭 Prosty System Zarządzania Magazynem")
    st.markdown("---")

    # 1. Panel Dodawania Towaru
    st.header("➕ Dodaj Nowy Towar")
    
    with st.form("add_form", clear_on_submit=True):
        item_to_add = st.text_input("Nazwa Towaru:", key="item_name_input")
        add_button = st.form_submit_button("Dodaj do Magazynu")
        
        if add_button:
            add_item(item_to_add.strip())
            
    st.markdown("---")

    # 2. Wyświetlanie Magazynu
    st.header("📋 Aktualny Stan Magazynu")
    
    inventory = get_inventory()
    
    if inventory:
        # Konwersja listy słowników na DataFrame dla ładniejszego wyświetlenia
        df = pd.DataFrame(inventory)
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("Magazyn jest pusty. Dodaj pierwszy towar!")

    st.markdown("---")

    # 3. Panel Usuwania Towaru
    st.header("❌ Usuń Towar (wg ID)")
    
    inventory_ids = [item['ID'] for item in inventory]
    
    if inventory_ids:
        # Możemy użyć st.selectbox, aby ułatwić wybór ID do usunięcia
        item_id_to_remove = st.selectbox(
            "Wybierz ID Towaru do Usunięcia:", 
            options=inventory_ids, 
            index=0
        )
        
        remove_button = st.button("Usuń z Magazynu")
        
        if remove_button:
            # Upewniamy się, że to jest liczba całkowita (choć selectbox to zapewnia)
            remove_item(int(item_id_to_remove))
            # Wymuszenie odświeżenia po usunięciu
            st.experimental_rerun()
            
    else:
        st.info("Brak towarów do usunięcia.")

if __name__ == "__main__":
    main()
