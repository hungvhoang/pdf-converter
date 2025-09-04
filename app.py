from flask import Flask, request, render_template, send_file
import os
from pdf2docx import Converter
from werkzeug.utils import secure_filename
import fitz  # PyMuPDF for PDF→Image

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        if "file" not in request.files or "format" not in request.form:
            return "File or format not provided", 400

        file = request.files["file"]
        output_format = request.form["format"]

        if file.filename == "":
            return "Empty filename", 400

        filename = secure_filename(file.filename)
        pdf_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(pdf_path)

        base_name = os.path.splitext(filename)[0]
        output_file = ""

        if output_format == "docx":
            output_file = os.path.join(OUTPUT_FOLDER, f"{base_name}.docx")
            cv = Converter(pdf_path)
            cv.convert(output_file, start=0, end=None)
            cv.close()

        elif output_format == "images":
            pdf_doc = fitz.open(pdf_path)
            image_dir = os.path.join(OUTPUT_FOLDER, f"{base_name}_images")
            os.makedirs(image_dir, exist_ok=True)
            for page_num in range(len(pdf_doc)):
                page = pdf_doc[page_num]
                pix = page.get_pixmap()
                img_path = os.path.join(image_dir, f"page_{page_num+1}.png")
                pix.save(img_path)
            pdf_doc.close()
            # for demo, just send first image
            output_file = os.path.join(image_dir, "page_1.png")

        elif output_format == "txt":
            pdf_doc = fitz.open(pdf_path)
            txt_path = os.path.join(OUTPUT_FOLDER, f"{base_name}.txt")
            with open(txt_path, "w", encoding="utf-8") as f:
                for page in pdf_doc:
                    f.write(page.get_text())
                    f.write("\n")
            pdf_doc.close()
            output_file = txt_path

        else:
            return "Unsupported format", 400

        return send_file(output_file, as_attachment=True)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
