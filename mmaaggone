import streamlit as st
import pandas as pd

# --------------------------
# Definicja i inicjalizacja stanów magazynu i historii
# --------------------------

# Używamy st.cache_resource, aby lista była inicjowana tylko raz
# Jest to sposób na utrzymanie stanu pomiędzy uruchomieniami bez st.session_state.

@st.cache_resource
def get_inventory():
    """Zwraca listę magazynową (stan aktualny)."""
    # Struktura elementu: {'ID': int, 'Nazwa Towaru': str, 'Ilość': int, 'Ilustracja URL': str}
    return []

@st.cache_resource
def get_history():
    """Zwraca zbiór (set) nazw wszystkich towarów, które kiedykolwiek były dodane."""
    return set()

# --------------------------
# Funkcje pomocnicze i logika
# --------------------------

def add_item(item_name, quantity, image_url):
    """Dodaje nowy towar do magazynu i aktualizuje historię."""
    item_name = item_name.strip()
    
    if not item_name or quantity <= 0:
        st.error("Wprowadź poprawną nazwę towaru i ilość większą niż 0.")
        return

    inventory = get_inventory()
    history = get_history()
    
    # Sprawdzenie, czy towar jest już w aktualnym magazynie
    for item in inventory:
        if item['Nazwa Towaru'].lower() == item_name.lower():
            # Towar już jest, aktualizujemy ilość
            item['Ilość'] += quantity
            st.success(f"Zaktualizowano: Dodano **{quantity}** sztuk towaru **{item_name}**. Obecna ilość: **{item['Ilość']}**.")
            return

    # Dodanie nowego towaru
    new_id = len(inventory) + 1
    new_item = {
        'ID': new_id,
        'Nazwa Towaru': item_name,
        'Ilość': quantity,
        'Ilustracja URL': image_url.strip()
    }
    inventory.append(new_item)
    
    # Dodanie nazwy do historii
    history.add(item_name.lower())
    
    st.success(f"Nowy towar dodany: **{item_name}** w ilości **{quantity}**.")

def remove_item(item_id):
    """Usuwa towar o podanym ID z magazynu. Historia pozostaje nietknięta."""
    inventory = get_inventory()
    
    initial_length = len(inventory)
    
    # Usuwamy element
    inventory[:] = [item for item in inventory if item['ID'] != item_id]
    
    if len(inventory) < initial_length:
        # Przeindeksowanie ID po usunięciu
        for i, item in enumerate(inventory):
            item['ID'] = i + 1
        st.warning(f"Usunięto towar o ID: **{item_id}**.")
    else:
        st.error(f"Nie znaleziono towaru o ID: **{item_id}** w magazynie.")

# --------------------------
# Interfejs użytkownika Streamlit
# --------------------------

def main():
    """Główna funkcja aplikacji Streamlit."""
    
    st.set_page_config(page_title="Prosty Magazyn 2.0", layout="wide")
    st.title("🏭 Prosty System Zarządzania Magazynem 2.0")
    st.markdown("---")
    
    inventory = get_inventory()
    history = get_history()

    # 1. Panel Dodawania Towaru
    st.header("➕ Dodaj Nowy Towar lub Zwiększ Ilość")
    
    with st.form("add_form", clear_on_submit=True):
        col1, col2 = st.columns([3, 1])
        with col1:
            item_to_add = st.text_input("Nazwa Towaru:", key="item_name_input")
        with col2:
            quantity_to_add = st.number_input("Ilość:", min_value=1, value=1, step=1, key="quantity_input")
            
        image_url = st.text_input("Adres URL Ilustracji (Opcjonalnie):", key="image_url_input")
        
        add_button = st.form_submit_button("Dodaj/Aktualizuj Magazyn")
        
        if add_button:
            add_item(item_to_add, quantity_to_add, image_url)
    
    st.markdown("---")

    # 2. Wyświetlanie Magazynu i Ilustracji
    st.header("📋 Aktualny Stan Magazynu")
    
    if inventory:
        # Tworzenie kolumny "Akcje" z obrazkami
        
        # Tworzenie DataFrame do wyświetlenia
        df_display = pd.DataFrame(inventory)
        
        # Usunięcie kolumny 'Ilustracja URL' z tabeli, ale wykorzystanie jej
        df_table = df_display.drop(columns=['Ilustracja URL'])
        
        st.dataframe(df_table, use_container_width=True, hide_index=True)
        
        # Sekcja wyświetlania ilustracji
        st.subheader("🖼️ Ilustracje Towarów")
        
        # Tworzenie kolumn dynamicznie
        cols = st.columns(min(len(inventory), 4)) # Maksymalnie 4 obrazki w rzędzie
        
        for i, item in enumerate(inventory):
            with cols[i % 4]:
                st.markdown(f"**{item['Nazwa Towaru']}** (ID: {item['ID']})")
                
                url = item['Ilustracja URL']
                if url:
                    # Wyświetlenie obrazka z URL
                    st.image(url, caption=f"{item['Nazwa Towaru']}", use_column_width=True)
                else:
                    st.empty() # Puste pole, jeśli brak URL

    else:
        st.info("Magazyn jest pusty. Dodaj pierwszy towar!")

    st.markdown("---")

    # 3. Sprawdzenie Historii Towaru
    st.header("📜 Historia Towaru")
    
    item_to_check = st.text_input("Sprawdź, czy towar był kiedyś w magazynie:", key="history_check_input")
    
    if st.button("Sprawdź Historię"):
        item_to_check_lower = item_to_check.strip().lower()
        if item_to_check_lower in history:
            st.success(f"**{item_to_check}** **BYŁ** już kiedyś w magazynie (znaleziony w historii).")
        elif item_to_check.strip():
            st.info(f"**{item_to_check}** **NIE BYŁ** dotąd rejestrowany w magazynie.")
        else:
            st.error("Wprowadź nazwę towaru do sprawdzenia.")

    st.markdown("---")

    # 4. Panel Usuwania Towaru
    st.header("❌ Usuń Towar (wg ID)")
    
    inventory_ids = [item['ID'] for item in inventory]
    
    if inventory_ids:
        item_id_to_remove = st.selectbox(
            "Wybierz ID Towaru do Usunięcia:", 
            options=inventory_ids, 
            key="remove_id_select"
        )
        
        remove_button = st.button("Usuń z Magazynu", key="remove_button")
        
        if remove_button:
            remove_item(int(item_id_to_remove))
            # Wymuszenie odświeżenia po usunięciu (dla aktualizacji selectbox)
            st.experimental_rerun()
            
    else:
        st.info("Brak towarów do usunięcia.")

if __name__ == "__main__":
    main()
