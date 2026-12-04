#!/usr/bin/env bash
# Usage: pdf_to_text.sh input.pdf output.txt
# Handles real PDFs (pdftotext) and plain-text files saved with a .pdf extension.
set -eu
in="$1"; out="$2"
if head -c 4 "$in" | grep -q '%PDF'; then
  pdftotext -layout "$in" "$out"
else
  tr -d '\r' < "$in" > "$out"
fi
sed -E -i 's/\f//g; /Evaluation Copy/d; /^[[:space:]]*$/d' "$out"
wc -w "$out"
