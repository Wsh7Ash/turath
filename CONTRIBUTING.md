# Contributing

Contributions must preserve the safety boundaries:

- use synthetic, public-domain, openly licensed, or collection-authorized fixtures only;
- include item-level provenance and rights manifests;
- keep OCR/entity outputs uncertain until reviewed;
- avoid publishing sensitive locations by default;
- add or update tests when changing rights, review, export, or takedown behavior.

Run `python -m unittest discover -s tests -v` and `node --check apps/workbench/app.js` before submitting changes.
