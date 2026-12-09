import sys
from pypdf import PdfReader, PdfWriter
old, new, out = sys.argv[1:4]
w = PdfWriter()
w.add_page(PdfReader(old).pages[0])            # page 1: the policy, unchanged
for pg in PdfReader(new).pages: w.add_page(pg)  # the 10 texts and the closing page
w.add_metadata({'/Title': 'The No-Chase Client Policy, plus the texts that back it up'})
with open(out, 'wb') as f: w.write(f)
