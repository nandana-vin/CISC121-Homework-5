import streamlit as st
from PIL import Image, ImageEnhance
from io import BytesIO

# Configure the application
st.set_page_config(
    page_title="Pixel Studio",
    layout="wide"
)

# Custom colours and styling
st.markdown("""
<style>
.stApp {
    background-color: #F5F0FF;
}

h1, h2, h3 {
    color: #563D7C;
}

.stButton > button,
.stDownloadButton > button {
    background-color: #7952B3;
    color: white;
    border-radius: 10px;
    width: 100%;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# Application title
st.title("Pixel Studio")
st.markdown("Your personal creative photo editor")
st.divider()

# Create two columns for the interface
controls, preview = st.columns([1, 2])

# Editing controls
with controls:
    st.header("Editing Tools")

    # Upload an image
    uploaded_file = st.file_uploader(
        "Upload Image",
        type=["jpg", "jpeg", "png"]
    )

    # Brightness slider
    brightness = st.slider(
        "Brightness",
        min_value=0,
        max_value=200,
        value=100
    )

    # Crop button
    if st.button("Crop Image"):
        st.info("Crop tool selected.")

# Image preview
with preview:
    st.header("Image Preview")

    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")

        # Adjust image brightness
        enhancer = ImageEnhance.Brightness(image)
        edited_image = enhancer.enhance(brightness / 100)

        # Display the image with a smaller preview size
        st.image(
            edited_image,
            caption="Your Photo",
            width=350
        )

        # Prepare the image for downloading
        buffer = BytesIO()
        edited_image.save(buffer, format="PNG")

        with controls:
            st.download_button(
                label="Save Image",
                data=buffer.getvalue(),
                file_name="edited_photo.png",
                mime="image/png"
            )

    else:
        st.info("Upload an image to begin editing.")

        with controls:
            st.button("Save Image", disabled=True)

# Footer
st.divider()
st.caption("Pixel Studio | CISC 121 Homework 5")