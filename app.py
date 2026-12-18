import io
import csv
import streamlit as st
from PIL import Image, ImageOps
import cv2
import numpy as np

st.set_page_config(
    page_title="Interactive Image Processing Laboratory",
    page_icon="🖼️",
    layout="wide"
)

MAX_IMAGE_SIDE = 1600

st.markdown("""
<style>

:root {
    --navy: #102a56;
    --blue: #2563eb;
    --blue-dark: #1d4ed8;
    --blue-soft: #eaf2ff;
    --ink: #172b4d;
    --muted: #64748b;
    --line: #dbe7f7;
}

.stApp {
    background:
        radial-gradient(circle at 8% 4%, rgba(191, 219, 254, 0.62), transparent 28%),
        radial-gradient(circle at 92% 12%, rgba(219, 234, 254, 0.75), transparent 25%),
        linear-gradient(145deg, #f4f8ff 0%, #fbfdff 52%, #edf4ff 100%);
    color: var(--ink);
}

.block-container {
    max-width: 1380px;
    padding-top: 1.7rem;
    padding-bottom: 3.5rem;
}

.hero-panel {
    position: relative;
    overflow: hidden;
    padding: 30px 34px;
    border: 1px solid rgba(255, 255, 255, 0.28);
    border-radius: 24px;
    background: linear-gradient(120deg, #102a56 0%, #174a91 58%, #2563eb 100%);
    box-shadow: 0 18px 42px rgba(30, 64, 125, 0.18);
    margin: 0 0 26px 0;
}

.hero-panel:after {
    content: "";
    position: absolute;
    width: 260px;
    height: 260px;
    right: -75px;
    top: -125px;
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 50%;
    box-shadow: 0 0 0 28px rgba(255,255,255,0.045), 0 0 0 58px rgba(255,255,255,0.035);
}

.hero-kicker {
    display: inline-block;
    padding: 6px 11px;
    margin-bottom: 12px;
    border: 1px solid rgba(255,255,255,0.25);
    border-radius: 999px;
    background: rgba(255,255,255,0.12);
    color: #dbeafe;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
}

.hero-title {
    position: relative;
    z-index: 1;
    margin: 0;
    color: #ffffff !important;
    font-size: clamp(1.8rem, 3.5vw, 2.7rem);
    line-height: 1.15;
    font-weight: 800;
    letter-spacing: -0.035em;
}

.hero-description {
    position: relative;
    z-index: 1;
    max-width: 760px;
    margin: 12px 0 0 0;
    color: #e5efff;
    font-size: 1rem;
    line-height: 1.65;
}

.hero-meta {
    position: relative;
    z-index: 1;
    margin-top: 18px;
    color: #c7dcff;
    font-size: 0.82rem;
    font-weight: 600;
    letter-spacing: 0.03em;
}

h2, h3 {
    color: #173e78 !important;
    font-weight: 750 !important;
    letter-spacing: -0.02em;
}

h2 {
    margin-top: 1.2rem !important;
}

h3 {
    padding-left: 12px;
    border-left: 4px solid #3b82f6;
    margin-top: 1.25rem !important;
    margin-bottom: 0.7rem !important;
}

p, label, .stMarkdown {
    color: var(--ink);
}

[data-testid="stCaptionContainer"] {
    color: var(--muted);
}

[data-testid="stFileUploader"] {
    padding: 16px;
    border: 1px solid #c9dcf7;
    border-radius: 18px;
    background: rgba(255,255,255,0.88);
    box-shadow: 0 8px 22px rgba(30, 64, 125, 0.055);
}

[data-testid="stFileUploader"] section {
    border-radius: 12px;
}

[data-testid="stMetric"] {
    min-height: 112px;
    padding: 15px 17px;
    border: 1px solid #dce8f8;
    border-radius: 16px;
    background: rgba(255,255,255,0.92);
    box-shadow: 0 7px 20px rgba(30, 64, 125, 0.055);
}

[data-testid="stMetricLabel"] {
    color: #64748b;
    font-weight: 650;
}

[data-testid="stMetricValue"] {
    color: #173e78;
    font-weight: 800;
}

[data-baseweb="select"] > div {
    border-color: #c8d9f0;
    border-radius: 12px;
    background: rgba(255,255,255,0.96);
}

[data-testid="stRadio"] > div {
    gap: 8px;
}

[data-testid="stRadio"] label {
    padding: 7px 12px;
    border: 1px solid #d8e5f6;
    border-radius: 999px;
    background: rgba(255,255,255,0.78);
}

[data-testid="stSlider"] [data-baseweb="slider"] {
    padding-top: 5px;
}

[data-testid="stAlert"] {
    border-radius: 13px;
    border: 1px solid #c9dcf7;
}

[data-testid="stImage"] img {
    border: 1px solid #dce7f5;
    border-radius: 16px;
    box-shadow: 0 8px 24px rgba(30, 64, 125, 0.09);
}

[data-testid="stExpander"] {
    border: 1px solid #d6e4f6;
    border-radius: 15px;
    background: rgba(255,255,255,0.8);
    overflow: hidden;
}

[data-testid="stExpander"] summary {
    color: #173e78;
    font-weight: 700;
}

.stDownloadButton > button {
    min-height: 3rem;
    border: 0;
    border-radius: 12px;
    background: linear-gradient(100deg, #1d4ed8, #2563eb);
    color: #ffffff;
    font-weight: 750;
    box-shadow: 0 8px 18px rgba(37, 99, 235, 0.2);
    transition: transform 120ms ease, box-shadow 120ms ease;
}

.stDownloadButton > button:hover {
    background: linear-gradient(100deg, #1e40af, #1d4ed8);
    color: #ffffff;
    transform: translateY(-1px);
    box-shadow: 0 11px 22px rgba(37, 99, 235, 0.25);
}

hr {
    border-color: rgba(148, 174, 211, 0.36);
}

@media (max-width: 700px) {
    .block-container {
        padding-top: 1rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }
    .hero-panel {
        padding: 23px 21px;
        border-radius: 19px;
    }
    [data-testid="stMetric"] {
        min-height: auto;
    }
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-panel">
    <div class="hero-kicker">MSc IT · Computer Vision Workspace</div>
    <div class="hero-title">Interactive Image Processing Laboratory</div>
    <div class="hero-description">
        Explore, analyse and transform digital images using a collection of
        classical image-processing and computer-vision techniques.
    </div>
    <div class="hero-meta">UPLOAD  ·  PROCESS  ·  ANALYSE  ·  EXPORT</div>
</div>
""", unsafe_allow_html=True)

st.subheader("01 | Upload Your Image")
st.caption(
    "Select a JPG, JPEG or PNG image to begin your processing experiments."
)

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    try:
        uploaded_file.seek(0)
        image = ImageOps.exif_transpose(Image.open(uploaded_file)).convert("RGB")
    except Exception:
        st.error("The selected file could not be opened as an image. Please try another JPG or PNG file.")
        st.stop()

    original_width, original_height = image.size
    file_size = uploaded_file.size / (1024 * 1024)

    if max(image.size) > MAX_IMAGE_SIDE:
        image.thumbnail((MAX_IMAGE_SIDE, MAX_IMAGE_SIDE), Image.Resampling.LANCZOS)
        st.info(
            f"For smoother performance, this large image is being processed at "
            f"{image.width} × {image.height} pixels. The uploaded original was "
            f"{original_width} × {original_height} pixels."
        )

    image_array = np.array(image)
    gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)

    st.subheader("Image Information")
    info_col1, info_col2, info_col3, info_col4 = st.columns(4)

    with info_col1:
        st.metric("Original Dimensions", f"{original_width} × {original_height}")
    with info_col2:
        st.metric("Working Dimensions", f"{image.width} × {image.height}")
    with info_col3:
        st.metric("File Size", f"{file_size:.2f} MB")
    with info_col4:
        st.metric("Total Pixels", f"{original_width * original_height:,}")

    st.divider()
    st.subheader("02 | Choose Processing Technique")

    techniques = [
        "Grayscale Conversion",
        "Gaussian Blur",
        "Canny Edge Detection",
        "Otsu Segmentation",
        "K-Means Color Segmentation",
        "Contour Detection & Measurement"
    ]

    transformation = st.selectbox(
        "Select a processing technique",
        techniques
    )

    descriptions = {
        "Grayscale Conversion": "Converts the colour image into shades of grey using pixel intensity values.",
        "Gaussian Blur": "Smooths the image and reduces fine details or noise using a Gaussian filter.",
        "Canny Edge Detection": "Detects significant intensity changes to identify object boundaries and edges.",
        "Otsu Segmentation": "Automatically calculates a threshold to separate foreground pixels from the background.",
        "K-Means Color Segmentation": "Groups similar-coloured pixels into a selected number of colour clusters.",
        "Contour Detection & Measurement": "Finds object boundaries and measures their area, perimeter and centroid."
    }
    st.info(descriptions[transformation])

    object_rows = []

    if transformation == "Grayscale Conversion":
        processed_image = gray.copy()

    elif transformation == "Gaussian Blur":
        filter_size = st.slider(
            "Gaussian Kernel Size",
            min_value=3,
            max_value=15,
            value=5,
            step=2,
            key="gaussian_kernel_size"
        )
        processed_image = cv2.GaussianBlur(
            image_array,
            (filter_size, filter_size),
            0
        )

    elif transformation == "Canny Edge Detection":
        lower_threshold = st.slider(
            "Lower Threshold",
            min_value=0,
            max_value=254,
            value=100,
            key="canny_lower_threshold"
        )
        upper_threshold = st.slider(
            "Upper Threshold",
            min_value=1,
            max_value=500,
            value=200,
            key="canny_upper_threshold"
        )
        if upper_threshold <= lower_threshold:
            upper_threshold = lower_threshold + 1

        processed_image = cv2.Canny(
            gray,
            lower_threshold,
            upper_threshold
        )

    elif transformation == "Otsu Segmentation":
        foreground_type = st.radio(
            "Object Appearance",
            ["Bright objects", "Dark objects"],
            horizontal=True,
            key="otsu_foreground_type"
        )
        otsu_mode = (
            cv2.THRESH_BINARY
            if foreground_type == "Bright objects"
            else cv2.THRESH_BINARY_INV
        )
        otsu_value, processed_image = cv2.threshold(
            gray,
            0,
            255,
            otsu_mode + cv2.THRESH_OTSU
        )
        st.caption(f"Automatically calculated Otsu threshold: {otsu_value:.0f}")

    elif transformation == "K-Means Color Segmentation":
        clusters = st.slider(
            "Number of Color Clusters (K)",
            min_value=2,
            max_value=8,
            value=4,
            key="segmentation_clusters"
        )

        max_segmentation_side = 500
        segmentation_scale = min(
            1.0,
            max_segmentation_side / max(image.width, image.height)
        )
        segmentation_width = max(1, int(image.width * segmentation_scale))
        segmentation_height = max(1, int(image.height * segmentation_scale))

        if segmentation_scale < 1.0:
            segmentation_source = cv2.resize(
                image_array,
                (segmentation_width, segmentation_height),
                interpolation=cv2.INTER_AREA
            )
        else:
            segmentation_source = image_array.copy()

        pixels = np.float32(segmentation_source.reshape((-1, 3)))

        if len(pixels) < clusters:
            st.warning("The image is too small for the selected number of clusters.")
            processed_image = image_array.copy()
        else:
            criteria = (
                cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER,
                10,
                1.0
            )
            cv2.setRNGSeed(42)
            _, labels, centers = cv2.kmeans(
                pixels,
                clusters,
                None,
                criteria,
                1,
                cv2.KMEANS_PP_CENTERS
            )
            segmented_small = centers.astype(np.uint8)[labels.flatten()]
            segmented_small = segmented_small.reshape(segmentation_source.shape)

            if segmentation_scale < 1.0:
                processed_image = cv2.resize(
                    segmented_small,
                    (image.width, image.height),
                    interpolation=cv2.INTER_NEAREST
                )
                st.caption(
                    "For performance, clustering was calculated on a reduced copy "
                    "and then enlarged to the working image dimensions."
                )
            else:
                processed_image = segmented_small

    elif transformation == "Contour Detection & Measurement":
        st.write(
            "Identify separate foreground objects and measure their shape "
            "using contour analysis."
        )

        foreground_type = st.radio(
            "Object Appearance",
            ["Bright objects", "Dark objects"],
            horizontal=True,
            key="contour_foreground_type"
        )
        threshold_method = st.selectbox(
            "Thresholding Method",
            ["Automatic (Otsu)", "Manual Threshold"],
            key="contour_threshold_method"
        )
        contour_threshold_mode = (
            cv2.THRESH_BINARY
            if foreground_type == "Bright objects"
            else cv2.THRESH_BINARY_INV
        )

        if threshold_method == "Automatic (Otsu)":
            threshold_value, object_mask = cv2.threshold(
                gray,
                0,
                255,
                contour_threshold_mode + cv2.THRESH_OTSU
            )
            st.caption(f"Automatically selected threshold: {threshold_value:.0f}")
        else:
            threshold_value = st.slider(
                "Threshold Value",
                0,
                255,
                127,
                key="contour_manual_threshold"
            )
            _, object_mask = cv2.threshold(
                gray,
                threshold_value,
                255,
                contour_threshold_mode
            )

        remove_noise = st.checkbox(
            "Remove small noise before detection",
            value=True,
            key="contour_remove_noise"
        )

        if remove_noise:
            cleanup_kernel_size = st.slider(
                "Noise Removal Kernel Size",
                3,
                11,
                3,
                2,
                key="contour_cleanup_kernel"
            )
            cleanup_iterations = st.slider(
                "Noise Removal Iterations",
                1,
                3,
                1,
                key="contour_cleanup_iterations"
            )
            cleanup_kernel = np.ones(
                (cleanup_kernel_size, cleanup_kernel_size),
                np.uint8
            )
            object_mask = cv2.morphologyEx(
                object_mask,
                cv2.MORPH_OPEN,
                cleanup_kernel,
                iterations=cleanup_iterations
            )

        maximum_area_control = max(1000, int(image.width * image.height * 0.25))
        minimum_object_area = st.slider(
            "Minimum Object Area (pixels²)",
            min_value=0,
            max_value=maximum_area_control,
            value=min(100, maximum_area_control),
            step=1,
            key="contour_minimum_area"
        )

        contours, _ = cv2.findContours(
            object_mask.copy(),
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )
        detected_contours = [
            contour for contour in contours
            if cv2.contourArea(contour) >= minimum_object_area
        ]
        detected_contours.sort(
            key=cv2.contourArea,
            reverse=True
        )

        processed_image = image_array.copy()
        total_detected_area = 0.0

        for object_number, contour in enumerate(detected_contours, start=1):
            area = float(cv2.contourArea(contour))
            perimeter = float(cv2.arcLength(contour, True))
            x, y, box_width, box_height = cv2.boundingRect(contour)
            moments = cv2.moments(contour)

            if moments["m00"] != 0:
                centroid_x = int(moments["m10"] / moments["m00"])
                centroid_y = int(moments["m01"] / moments["m00"])
            else:
                centroid_x = x + box_width // 2
                centroid_y = y + box_height // 2

            cv2.drawContours(
                processed_image,
                [contour],
                -1,
                (0, 190, 90),
                2
            )
            cv2.rectangle(
                processed_image,
                (x, y),
                (x + box_width, y + box_height),
                (30, 110, 245),
                2
            )
            cv2.circle(
                processed_image,
                (centroid_x, centroid_y),
                4,
                (255, 70, 40),
                -1
            )
            cv2.putText(
                processed_image,
                str(object_number),
                (x, max(18, y - 7)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (20, 45, 110),
                2,
                cv2.LINE_AA
            )

            object_rows.append({
                "Object": object_number,
                "Area (px²)": round(area, 2),
                "Perimeter (px)": round(perimeter, 2),
                "Centroid X": centroid_x,
                "Centroid Y": centroid_y,
                "Bounding Box": f"({x}, {y}, {box_width}, {box_height})"
            })
            total_detected_area += area

        if detected_contours:
            average_area = total_detected_area / len(detected_contours)
            result_col1, result_col2, result_col3 = st.columns(3)
            with result_col1:
                st.metric("Objects Detected", len(detected_contours))
            with result_col2:
                st.metric("Total Object Area", f"{total_detected_area:,.0f} px²")
            with result_col3:
                st.metric("Average Object Area", f"{average_area:,.1f} px²")

            st.caption(
                "Measurements use the working image dimensions shown above. "
                "Contour area is an estimate in pixels², not a physical-world measurement."
            )
            st.dataframe(
                object_rows,
                use_container_width=True,
                hide_index=True
            )

            csv_buffer = io.StringIO()
            csv_fields = [
                "Object",
                "Area (px²)",
                "Perimeter (px)",
                "Centroid X",
                "Centroid Y",
                "Bounding Box"
            ]
            csv_writer = csv.DictWriter(
                csv_buffer,
                fieldnames=csv_fields
            )
            csv_writer.writeheader()
            csv_writer.writerows(object_rows)

            st.download_button(
                label="Download Object Measurements (CSV)",
                data=csv_buffer.getvalue().encode("utf-8-sig"),
                file_name="object_measurements.csv",
                mime="text/csv",
                use_container_width=True,
                key="download_object_measurements"
            )
        else:
            st.warning(
                "No objects passed the selected area filter. Try changing "
                "the object appearance, threshold or minimum area."
            )

    st.divider()
    st.subheader("03 | Image Preview")

    original_col, processed_col = st.columns(2)
    with original_col:
        st.image(
            image,
            caption="Original Image",
            use_container_width=True
        )
    with processed_col:
        st.image(
            processed_image,
            caption=transformation,
            use_container_width=True
        )

    with st.expander("04 | Histogram Analysis", expanded=False):
        if len(processed_image.shape) == 3:
            processed_gray = cv2.cvtColor(
                processed_image,
                cv2.COLOR_RGB2GRAY
            )
        else:
            processed_gray = processed_image

        original_histogram = cv2.calcHist(
            [gray], [0], None, [256], [0, 256]
        ).flatten()
        processed_histogram = cv2.calcHist(
            [processed_gray], [0], None, [256], [0, 256]
        ).flatten()

        st.write("Original and processed grayscale intensity distribution")
        st.line_chart({
            "Original Image": original_histogram.tolist(),
            "Processed Image": processed_histogram.tolist()
        }, height=250)

        rgb_histograms = {}
        for channel_index, channel_name in enumerate(["Red", "Green", "Blue"]):
            channel_histogram = cv2.calcHist(
                [image_array],
                [channel_index],
                None,
                [256],
                [0, 256]
            ).flatten()
            rgb_histograms[channel_name] = channel_histogram.tolist()

        st.write("Original RGB channel distribution")
        st.line_chart(rgb_histograms, color=["red", "green", "blue"], height=220)

    with st.expander("05 | Image Statistics", expanded=False):
        if len(processed_image.shape) == 3:
            processed_gray_for_stats = cv2.cvtColor(
                processed_image,
                cv2.COLOR_RGB2GRAY
            )
        else:
            processed_gray_for_stats = processed_image

        stat_col1, stat_col2, stat_col3 = st.columns(3)
        with stat_col1:
            st.metric("Original Mean Intensity", f"{np.mean(gray):.2f}")
        with stat_col2:
            st.metric("Processed Mean Intensity", f"{np.mean(processed_gray_for_stats):.2f}")
        with stat_col3:
            st.metric("Processed Contrast (Std. Dev.)", f"{np.std(processed_gray_for_stats):.2f}")

    st.divider()
    st.subheader("06 | Download Processed Image")

    download_buffer = io.BytesIO()
    Image.fromarray(processed_image).save(
        download_buffer,
        format="PNG"
    )
    download_name = transformation.lower().replace(" ", "_").replace("-", "_")

    st.download_button(
        label="Download Processed Image",
        data=download_buffer.getvalue(),
        file_name=f"{download_name}.png",
        mime="image/png",
        use_container_width=True
    )
else:
    st.info("Upload an image to access the six selected processing techniques and analysis features.")
