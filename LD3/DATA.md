# Oz corpus / Ozo ištraukos

Original: L. Frank Baum, The Wonderful Wizard of Oz (1900). Project Gutenberg eBook55, text updated2024-12-29; downloaded2026-10-21 from https://www.gutenberg.org/ebooks/55.txt.utf-8. Source page:https://www.gutenberg.org/ebooks/55. Only English original prose is selected; no modern translation, film material, illustrations or new edition artwork.

The author's original prose is out of its ordinary term of protection in Lithuania/EU (Baum died1919; life+70 framework). Project Gutenberg expressly labels its US status; retain the full downloaded ebook's header/license and credits when redistributing that file, and check the edition-specific terms. The raw file with those notices remains in DATA. License information:https://www.gutenberg.org/policy/license and https://eur-lex.europa.eu/eli/dir/2006/116/2011-10-31/eng/pdf.

12 selections, one each from chapters I–XII;152–269 whitespace-separated words. Complete paragraphs, except chapterIII's deliberately bounded dialogue and chapterVII's selected opening exchange; no rewriting or stitching across chapters. OZ-01–08 validation;OZ-09–12 test. No fine-tuning or training split. Chapters do not cross local splits; the same novel's characters/style recur, so this is not an unseen-book evaluation. Pretrained exposure to this famous novel is unknown; students must judge only evidence in the given excerpt.

Working reference summaries and fact lists were authored with AI assistance for these exact excerpts and checked against the source; they are **not independent expert gold labels**. Judge disputed facts against the source, not the reference wording. Paraphrases can be valid despite low ROUGE. References must not enter model input. Do not use internet chapter summaries that include facts outside the excerpt.

Moodle provides Lab03_Data.zip separately from the code ZIP. It contains the pinned oz12.jsonl (12 source excerpts, working references and fact lists), a source-only oz_sources.jsonl, and this provenance notice. Complete your independent analyses using source-only texts before opening reference fields. The openly solved OZ-03 is the exception. Both course languages use the same English data. Unzip Lab03_Data.zip beside your extracted code package; follow RUN.md. oz_manifest.json pins the selected hash; prepare_data.py verifies it. Full raw ebook and model weights remain outside the student package; setup downloads the two pinned public models. Teacher solutions are excluded.

The12 excerpts are a deliberately smaller replacement for the previous1200/200 project; do not present4 test cases as a statistical benchmark. Broader external evaluation is optional future work, not a hidden requirement.


2026-10-21 embedding revision:the12 source selections,references and splits are byte-identical. Only sentence selection changes from TF-IDF to frozen all-MiniLM-L6-v2 (Apache2,commit1110a243fdf4706b3f48f1d95db1a4f5529b4d41). Encoder returns384D vectors;student ranks against normalized sentence centroid. T5-small remains the same. Prior Oz TF-IDF package is archived in planning/archive/l3_oz_tfidf_before_embeddings_2026-10-21/.
