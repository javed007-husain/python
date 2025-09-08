from pypdf import PdfWriter

# PDF merger object
merger = PdfWriter()

n = int(input("How many PDFs do you want to merge? "))
for i in range(n):
    name = input(f"Enter the path or name of PDF {i+1}: ")
    try:
        merger.append(name)
    except FileNotFoundError:
        print(f"❌ File not found: {name}. Skipping this file.")
    except Exception as e:
        print(f"⚠️ Could not add {name}: {e}")

# final merged PDF
merger.write("merged-pdf.pdf")
merger.close()

print("✅ PDFs merged successfully into 'merged-pdf.pdf'")
