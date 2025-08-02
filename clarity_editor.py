
import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io
import zipfile

st.set_page_config(page_title="Clarity Editor Pro", layout="centered")

st.markdown("![Clarity Logo](https://raw.githubusercontent.com/openai/clarity-brand-assets/main/clarity_logo_banner.png)")
st.title("✨ Clarity Editor Pro")
st.markdown("**Create with Clarity. Share with Purpose.**")
st.markdown("---")

avatar = st.file_uploader("Upload avatar or background image", type=["jpg", "png"])

# Font selection
font_options = ["Poppins", "Montserrat", "Playfair Display", "Sora", "Inter", "Great Vibes"]
selected_font = st.selectbox("Choose a font", font_options)

# Color pickers
text_color = st.color_picker("Text Color", "#FFFFFF")
bg_color = st.color_picker("Background Color", "#000000")

# Multiple quotes
quote1 = st.text_input("Quote 1 (top)", "")
quote2 = st.text_input("Quote 2 (middle)", "")
quote3 = st.text_input("Quote 3 (bottom)", "")

# Preview + rendering
if avatar and (quote1 or quote2 or quote3):
    image = Image.open(avatar).convert("RGBA")
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default()

    # Add background rectangle
    draw.rectangle([0, image.height - 120, image.width, image.height], fill=bg_color)

    # Draw quotes with spacing
    spacing = 30
    y_pos = image.height - 100
    for quote in [quote1, quote2, quote3]:
        if quote:
            draw.text((20, y_pos), quote, fill=text_color, font=font)
            y_pos += spacing

    st.image(image, caption="🔍 Pro Preview", use_column_width=True)

    # Export PNG
    img_output = io.BytesIO()
    image.save(img_output, format="PNG")
    st.download_button("📥 Download Branded Image", img_output.getvalue(), file_name="clarity_pro_preview.png")

    # Export ZIP
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "a", zipfile.ZIP_DEFLATED) as zip_file:
        zip_file.writestr("quotes.txt", "\n".join(filter(None, [quote1, quote2, quote3])))
        img_output.seek(0)
        zip_file.writestr("clarity_pro_preview.png", img_output.read())
    zip_buffer.seek(0)
    st.download_button("📦 Download Clarity Pro Kit (.zip)", zip_buffer, file_name="clarity_pro_kit.zip")

    # Share buttons
    st.markdown("---")
    msg = quote1 or quote2 or quote3
    whatsapp_url = f"https://api.whatsapp.com/send?text={msg.replace(' ', '%20')}"
    email_url = f"mailto:?subject=Clarity%20Preview&body={msg.replace(' ', '%20')}"

    st.markdown(f"[📤 Share via WhatsApp]({whatsapp_url})")
    st.markdown(f"[✉️ Share via Email]({email_url})")

else:
    st.info("Upload an image and enter at least one quote to preview.")
