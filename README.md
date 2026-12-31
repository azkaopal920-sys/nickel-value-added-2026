# Who Gets the Value Added from Nickel?

*Value Added Nikel untuk Siapa?* December 2026, in Indonesian.
Azka Azfalah Nauval, Economics and Development Studies, Universitas Padjadjaran.
[Read the study (PDF)](08_tulisan/Kajian%20Value%20Added%20Nikel%20untuk%20Siapa.pdf) | [LinkedIn post](https://lnkd.in/p/gpRs7gEE)

**Question.** For every extra Rp100 of output in Indonesia's nickel smelter regencies, how much became household spending?

**Findings**
- Between Rp0.8 and Rp17.8 in five smelter regencies, against Rp56.5 and Rp62.6 in two comparators (2021 to 2025).
- Real GRDP rose 464% in Central Halmahera. Real spending per person grew 3.3% a year in smelter regencies and 3.8% in the comparators.

![Household spending per extra Rp100](06_grafik_final/PNG_EN/Gambar%2009.png)

## Method
Extra household spending divided by extra GRDP at current prices, recalculated over five periods and cross-checked with the national household survey. Seven regencies, 2019 to 2025, 49 regency-years.

## Files
| Folder | Contents |
|---|---|
| `01_data_mentah/` | Source files that are small enough to share |
| `02_data_olah/` | Clean data, with a data dictionary |
| `03_python/` | Processing and checks |
| `04_stata/` | The main results again in Stata, with the log. All 23 checks match Python |
| `05_hasil/` | Tables, logs and checks against the sources |
| `06_grafik_final/` | One script per chart, with PNG and SVG in Indonesian and English |
| `08_tulisan/` | The study (PDF), sources, method and limits (Indonesian) |

## Running the code
```
pip install -r 06_grafik_final/kode/requirements.txt
python 03_python/01_hasil_utama.py
python 06_grafik_final/kode/jalankan_semua.py
```
`08_jejak_sumber.py` needs the BPS PDFs, which are not in this repository. Links are in `08_tulisan/DAFTAR_SUMBER.txt`.

## My role
Topic, framework, data processing (Python, Stata), choice of findings, editing and layout (Canva). AI helped with source search, code, draft text, charts and checks.

## Limits
A comparison of patterns, not a causal test. There are only two comparators, and the 2025 figures are preliminary.

Map boundaries: BPS and OCHA through geoBoundaries, CC BY 3.0 IGO. Font: Inter, SIL Open Font License.
