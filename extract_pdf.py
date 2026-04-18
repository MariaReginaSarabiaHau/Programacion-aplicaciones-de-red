from pathlib import Path

pdf_path = Path(r"c:\Users\regin\OneDrive\Escritorio\Redes\Actividad.pdf")
print('PDF exists:', pdf_path.exists())

libraries = ['PyPDF2', 'pdfplumber', 'fitz']
for lib in libraries:
    try:
        module = __import__(lib)
        print(f'library available: {lib}')
    except Exception as e:
        print(f'library missing: {lib} ({type(e).__name__})')

print('---')

try:
    import PyPDF2
    print('Using PyPDF2')
    reader = PyPDF2.PdfReader(str(pdf_path))
    print('pages:', len(reader.pages))
    for i, page in enumerate(reader.pages[:3], start=1):
        text = page.extract_text() or ''
        print(f'--- page {i} ---')
        print(text[:1000])
except Exception as e:
    print('PyPDF2 error:', type(e).__name__, e)

print('---')

try:
    import pdfplumber
    print('Using pdfplumber')
    with pdfplumber.open(str(pdf_path)) as pdf:
        print('pages:', len(pdf.pages))
        for i, page in enumerate(pdf.pages[:3], start=1):
            text = page.extract_text() or ''
            print(f'--- page {i} ---')
            print(text[:1000])
except Exception as e:
    print('pdfplumber error:', type(e).__name__, e)

print('---')

try:
    import fitz
    print('Using fitz')
    doc = fitz.open(str(pdf_path))
    print('pages:', len(doc))
    for i in range(min(3, len(doc))):
        text = doc[i].get_text() or ''
        print(f'--- page {i+1} ---')
        print(text[:1000])
except Exception as e:
    print('fitz error:', type(e).__name__, e)
