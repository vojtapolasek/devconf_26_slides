#!/bin/bash
pandoc -t slidy --embed-resources --standalone \
  --css responsive.css \
  --include-in-header viewport.html \
  -o slides_final.html slides_final.md
