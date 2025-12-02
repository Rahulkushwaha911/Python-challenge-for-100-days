# Write a program to manipulate pdf files using pyPDF. Your programs should be able to merge multiple pdf files into a single pdf. YOu are welcome to add more funcitionalities 
# It is capable of splitting, merging,cropping,and transforming the pafes of pdf files. It can also ass custom data, viewing optinons, and passwords to pdf files. pypdf can retrieve text and metadata froms pdfs as well.
""".\myenv\Scripts\activate.ps1
python -m venv myenv"""
from pypdf import PdfReader
# creating a pdf reader object
reader=PdfReader("example.pdf")
#printing number of pages in pdf
print(len(reader.pages))
#creating a page object 

page=reader.pages[0]
#extracting the text from pdf

print(page.extract_text())
