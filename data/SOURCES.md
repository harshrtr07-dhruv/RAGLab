# Sources for the raw documents

Every document in the corpus has a row here. The files themselves are not in this repository. To
download them into `data/raw/corpus1/`, run:

```
python -m uv run python -m raglab.ingest.fetch
```

The command checks each file against its SHA-256, so everyone works on identical documents. If a
website changes a file, the command reports it and does not save the new version.

**To add a document:** add a row with `-` in backticks as the SHA-256, run the command, and paste in
the hash it prints. In links, write a space as `%20`, `(` as `%28` and `)` as `%29`.

## Corpus 1: Indian government schemes

Accessed 2026-12-30. "Terms" refers to the table below.

| File | Title | Language | Pages | Terms | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| pmkisan_guidelines_en.pdf | [PM-KISAN operational guidelines (revised 29 March 2020)](https://pmkisan.gov.in/Documents/RevisedPM-KISANOperationalGuidelines%28English%29.pdf) | en | 12 | PM-KISAN | `ae82cac83f61a5fa5049387a7c13e00c6d55cef0e9163deb5497dc86c86d697f` |
| pmkisan_faq_en.pdf | [PM-KISAN frequently asked questions](https://pmkisan.gov.in/Documents/RevisedFAQ.pdf) | en | 9 | PM-KISAN | `95d4e2892b4b351e599bf903f8c6f89b20d4b74831eb8f1a0e61a2a66771ff86` |
| pmkisan_pib_2025_en.pdf | [21st instalment of PM-KISAN (November 2025)](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251120700401.pdf) | en | 7 | PIB | `020f12643cd77501713c64353f2139e1738fad53dda1314c1caff92b2c3c9e78` |
| svanidhi_guidelines_en.pdf | [PM SVANidhi scheme guidelines](https://www.mohua.gov.in/static/uploads/2026/01/bde957bc3a87fb001c05ddd09484edda.pdf) | en | 15 | MoHUA | `c3e73b7107ee281e8c875478604722d0fdb8234ed0f4ebd8644a79d7722c43be` |
| svanidhi_loan_guidelines_en.pdf | [PM SVANidhi loan operational guidelines](https://www.mohua.gov.in/static/uploads/2026/01/a3a17370145e0870a79df74bfbab766f.pdf) | en | 22 | MoHUA | `a61b65545fc35231963363f91ea046624edb1560003b7af8d3071f471dbb1455` |
| svanidhi_pib_2025_en.pdf | [SVANidhi: Empowering Street Vendors (December 2025)](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/dec/doc20251220739401.pdf) | en | 5 | PIB | `67f9e23db4b4287b5d1819b5789375fd277bf098eaf2d2a38859b6359bbf1139` |
| pmayu2_guidelines_en.pdf | [PMAY-U 2.0 scheme guidelines (September 2024)](https://pmaymis.gov.in/PMAYMIS2_2024/Operational-Guidelines-of-PMAY-U-2.pdf) | en | 112 | PMAY-U | `74c4f6724f6645f08463e9b09009edd3ddd720739bf2a13af0f4bf22fea4b0f3` |
| pmayu2_angikaar_2025_en.pdf | [Angikaar 2025 operational guidelines](https://pmaymis.gov.in/PMAYMIS2_2024/Angikaarassets/img/Angikaar%202025%20Operational%20Guidelines.pdf) | en | 12 | PMAY-U | `47664b372ddae308aa1fcbfe0051f6c919755f66974217ec6007ed8095e07ee0` |
| pmayu2_pib_2024_en.pdf | [PMAY-U 2.0 background note (September 2024)](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2024/sep/doc2024930405701.pdf) | en | 4 | PIB | `092942a72b195e77cc0d8fa5a12d22960f7cd389f18495cb848271a709fc555a` |
| vishwakarma_guidelines_en.pdf | [PM Vishwakarma guidelines for implementation](https://pmvishwakarma.gov.in/FileHandling/ViewFile/MiscFiles%5CPM%20Vishwakarma-Guidelines.pdf) | en | 64 | PM Vishwakarma | `086af1fbcb798c584d15c9cccc765d78e2271e5eeb6b53893d3fd9b7bd843208` |
| vishwakarma_pib_2025_en.pdf | [PM Vishwakarma: Honouring Heritage, Powering Progress (September 2025)](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/sep/doc2025916638501.pdf) | en | 8 | PIB | `cd1275f8f438c9e405b31bff466a4d28f217b8011d7660aa84ad51293e17b696` |
| suryaghar_guidelines_en.pdf | [PM-Surya Ghar guidelines: financial assistance to residential consumers (June 2024)](https://jbvnl.co.in/SOLAR/Operational%20Guidelines%20to%20PM%20Suryaghar%207%20June%2024.pdf) | en | 57 | Surya Ghar | `2de9b3faf765c18b9ea902271c3f431a6550e7b07bd007597e435a7c87ef368d` |
| apy_pib_2025_en.pdf | [Atal Pension Yojana (May 2025)](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/may/doc202558551701.pdf) | en | 4 | PIB | `a660f44cb5e3fd4f3b7dab5f094a7e2a3eb93e7eb304f7f6f5d37c580346e428` |
| pmjay_pib_2022_en.pdf | [Ayushman Bharat explainer (April 2022)](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2022/apr/doc202243051901.pdf) | en | 9 | PIB | `2c88c1ef3818ec2cb9ad7a3122c7ba2630ae7765d8d831f350c548731ddb1659` |
| jjm_pib_2025_en.pdf | [Jal Jeevan Mission (October 2025)](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/oct/doc20251026676401.pdf) | en | 8 | PIB | `e16a2fef51373b04478fae550d3d14cdd7e1e45d2ff056f33ca7493ca977832b` |
| welfare_pib_2026_en.pdf | [Empowering the Poor: A Decade of Inclusive Transformation (June 2026)](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/jun/doc202668886501.pdf) | en | 27 | PIB | `9bf56332668c0005f119722b7a82982cb239dfec26f6e5bc5c27b53cdff40a69` |
| poshan2_pib_2022_hi.txt | [Saksham Anganwadi and Poshan 2.0 guidelines issued (August 2022)](https://pib.gov.in/PressReleasePage.aspx?PRID=1847666) | hi | web | PIB | `16ae3a59bcc2d43fae54f95b4e2d7b8c0155ca6caf2b35d28844257dc0c94624` |
| vishwakarma_pib_2023_hi.txt | [PM Vishwakarma: main features and guidelines (September 2023)](https://pib.gov.in/PressReleasePage.aspx?PRID=1959157) | hi | web | PIB | `eb1694affbf751c773812d49576a22634a14a3d59f4d56894b086544fb736ddc` |
| jjm_pib_2025_hi.txt | [Jal Jeevan Mission (October 2025)](https://pib.gov.in/PressReleasePage.aspx?PRID=2182569) | hi | web | PIB | `8197fa1aacc684c31bf2197eeb15f1bfe06ba210ccee45cf22bd8bcb23049f54` |
| pmkisan_pib_2025_hi.txt | [21st instalment of PM-KISAN (November 2025)](https://pib.gov.in/PressReleasePage.aspx?PRID=2192091) | hi | web | PIB | `99c968522d7dfe93ac425111777c60eaa72186b470fde976874a3ba42285c6c5` |
| svanidhi_pib_2026_hi.txt | [Implementation of PM SVANidhi (July 2026)](https://pib.gov.in/PressReleasePage.aspx?PRID=2288588) | hi | web | PIB | `eeb8ee4d3aac738eb9623027bdd83038907a841b50fda0c53736b4349d1f918b` |
| poshan_pib_2026_hi.txt | [Mission Saksham Anganwadi and Poshan 2.0: child nutrition (July 2026)](https://pib.gov.in/PressReleasePage.aspx?PRID=2288834) | hi | web | PIB | `6f7b3cffdc2a473dbcab7ed3204f9d2676e3bb1f69d32a7ec7aaf634ee56e003` |
| pmayu2_pib_2026_hi.txt | [Urban housing through PMAY-U 2.0 (July 2026)](https://pib.gov.in/PressReleasePage.aspx?PRID=2290109) | hi | web | PIB | `dbde15a43450450ea946a13de8eb91770392a24e4d6c29cba44652269b374cd1` |

### Terms of use

Checked on 2026-12-30. We commit links and hashes only, never the documents.

| Terms | What the site says | What it means for us |
| --- | --- | --- |
| PIB | [Free to reproduce](https://pib.gov.in/Content/102_2_Copyright-Policy.aspx) without prior approval; third-party material is excluded | Text may be quoted, with credit |
| PM-KISAN | [Free to reproduce](https://pmkisan.gov.in/CopyrightPolicy.aspx) after getting permission by email | Ask before publishing extracts |
| PMAY-U | [Not to be reproduced](https://pmaymis.gov.in/PMAYMIS2_2024/Copyright.html), in part or in full, without permission | Ask before publishing extracts |
| MoHUA | Copyright page not found | Treat as restricted until checked |
| PM Vishwakarma | Copyright page not found | Treat as restricted until checked |
| Surya Ghar | Copy hosted by a Jharkhand state electricity company; terms not found | Replace with the ministry's (MNRE) copy if possible |

This matters at release: the published test set must not include long passages from restricted
documents.

### Hindi documents

None of the ten Hindi PDFs we tested could be used. They look correct on screen, but the extracted
text has wrong letters: in the PMAGY guidelines, `विषय` becomes `ववषय`. We tested all ten with pdfium
and two of them with pypdf as well. PIB also publishes its Hindi releases as web pages with correct
text, so the Hindi documents here are saved from those pages as `.txt` files.

### Rejected

| Document | Reason |
| --- | --- |
| PMAGY guidelines (Hindi PDF) | Broken Hindi text |
| PM-FME note, September 2025 (Hindi PDF) | Broken Hindi text |
| Eight other PIB notes, 2024 to 2026 (Hindi PDFs) | Broken Hindi text |
| PM-KMY operational guidelines (bilingual PDF) | English part is fine, Hindi part is broken |
| Atal Pension Yojana subscriber brochure (PDF) | One of its two pages has no usable text |
