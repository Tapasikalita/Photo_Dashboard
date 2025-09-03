import streamlit as st

st.title("📸 Friends Group Photo Dashboard")

uploaded_photos = st.file_uploader(
    "Upload Photos (use naming like A_photo1.jpg, B_photo2.png, etc.)",
    type=["jpg", "png", "jpeg"],
    accept_multiple_files=True
)

if uploaded_photos:
    persons = sorted(set([photo.name.split("_")[0] for photo in uploaded_photos]))
    person = st.selectbox("Choose a Person", persons)

    st.subheader(f"📂 Showing Photos for: {person}")
    photos_for_person = [photo for photo in uploaded_photos if photo.name.startswith(person + "_")]

    if photos_for_person:
        for photo in photos_for_person:
            st.image(photo, caption=photo.name, use_column_width=True)
    else:
        st.warning("No photos found for this person.")
