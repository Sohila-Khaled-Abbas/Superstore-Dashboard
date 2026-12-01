# Contributing

Contributions that improve report clarity, model documentation, accessibility, or validation are welcome.

## Before opening a pull request

1. Keep changes focused and explain the business or learning benefit.
2. Preserve the existing Power BI project structure and required report resources.
3. Run `python tools/validate_project.py` from the repository root.
4. If you changed the report or model, describe the change and include before/after screenshots where practical.
5. For data or model changes, document lineage impact, refresh implications, relationship changes, and affected DAX measures.
6. Do not include credentials, private data, or sensitive report exports.

## Data and model changes

For changes affecting source fields, relationships, date roles, measure dependencies, or refresh behavior:

- Update [`docs/data-model.md`](docs/data-model.md) with the lifecycle or lineage impact.
- Verify the fact grain and dimension keys remain unique and consistent.
- Repoint and refresh the local CSV source before publishing.
- Test active and inactive date relationships, filter context, subtotals, and affected report visuals.
- Preserve source provenance and document schema or encoding changes in the pull request.

The report is built with Power BI Desktop, so the automated validator cannot replace opening and checking visual changes in Power BI.

## Pull requests

Use the pull request template to summarize the change, validation, and any visual impact. Small documentation fixes are welcome too.
