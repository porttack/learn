#!/bin/sh
# usage: make.sh   (needs python-docx in $PY, default python3, and Google Chrome)
cd "$(dirname "$0")"
${PY:-python3} build.py .
for f in pico-2-2-potentiometer-worksheet pico-2-2-potentiometer-worksheet-KEY; do
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu \
    --no-pdf-header-footer --print-to-pdf="$f.pdf" "file://$PWD/$f.html" 2>/dev/null
  rm "$f.html"
  echo "$f: $(pdfinfo "$f.pdf" | grep Pages)"
done
