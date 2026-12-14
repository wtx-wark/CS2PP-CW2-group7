"""Interactive Version 1-L QR code application."""

import streamlit as st

from qr_version1_l_cli import generate_report, MAX_BYTES
from qr_renderer import render_qr


st.set_page_config(
    page_title="QR Code Generator",
    page_icon="🔳",
    layout="centered"
)


def clear_result():
    """Remove previously generated results."""

    st.session_state["qr_image"] = None
    st.session_state["error"] = None


if "qr_image" not in st.session_state:
    clear_result()


st.title("QR Code Generator")

st.caption(
    "Version 1 | Error Correction Level L | Mask Pattern 0"
)

st.write(
    "Enter a short message or URL to generate a QR code."
)

user_input = st.text_input(
    "Enter text or URL",
    placeholder="Example: known",
    on_change=clear_result
)

st.caption(
    f"Maximum capacity: {MAX_BYTES} bytes using ISO-8859-1."
)


if st.button("Generate QR Code", type="primary"):

    clear_result()

    try:
        if not user_input:
            raise ValueError("Please enter some text.")

        try:
            encoded = user_input.encode("iso-8859-1")
        except UnicodeEncodeError:
            raise ValueError(
                "Unsupported characters. "
                "Please use ISO-8859-1 compatible text."
            ) from None

        if len(encoded) > MAX_BYTES:
            raise ValueError(
                f"Input contains {len(encoded)} bytes. "
                f"The maximum is {MAX_BYTES} bytes."
            )

        report, matrix = generate_report(user_input)

        if matrix is None:
            raise ValueError("QR code generation failed.")

        st.session_state["qr_image"] = render_qr(matrix)

    except ValueError as error:
        st.session_state["error"] = str(error)

    except Exception:
        st.session_state["error"] = (
            "An unexpected generation error occurred."
        )


if st.session_state["error"]:
    st.error(st.session_state["error"])


if st.session_state["qr_image"] is not None:

    st.success("QR code generated successfully.")

    st.image(
        st.session_state["qr_image"],
        caption="Generated QR Code",
        width=348
    )

    st.download_button(
        label="Save QR Code as PNG",
        data=st.session_state["qr_image"],
        file_name="qr_code.png",
        mime="image/png"
    )


st.divider()

st.warning(
    "Do not enter passwords, financial details "
    "or sensitive personal information. "
    "Always verify a scanned URL before opening it."
)


with st.expander("Information"):

    st.subheader("How it works")

    st.write(
        "The application converts user input into "
        "ISO-8859-1 bytes and uses the existing "
        "QR encoding module to construct a 21 x 21 matrix."
    )

    st.subheader("Data integrity")

    st.write(
        "Reed-Solomon error correction is used at Level L. "
        "Input validation prevents unsupported characters "
        "and data exceeding the available capacity."
    )

    st.subheader("Data protection")

    st.write(
        "This application processes input in memory "
        "and does not automatically save user messages "
        "to a database or log file. "
        "PNG images are saved only when requested."
    )

    st.subheader("Security")

    st.write(
        "QR codes are not encrypted and may contain "
        "malicious links. The application does not "
        "automatically visit or verify entered URLs."
    )

    st.subheader("Limitations")

    st.write(
        "This application supports Version 1, "
        "Error Correction Level L, Mask Pattern 0 "
        "and a maximum capacity of 17 bytes."
    )
    