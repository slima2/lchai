# CHANGELOG 2026-12-25 — Observaciones al Springer Thesis Book (solo `rev_11 copy/BOOK_Springer`)

Alcance: únicamente los `.tex` de `SLIMA_Thesis_Research_ver_2026_rev_11 copy/BOOK_Springer/`
(copiados desde `rev_11/BOOK_Springer` el 2026-12-25 antes de editar). No se tocó ningún otro
LaTeX (ni `rev_11/`, ni `chapters/` de la tesis, ni `LCHAI v2/thesis_edits`). Ningún número de
resultado cambió. Publicado en el repositorio nuevo `slima2/lchai2`.

## 1. Fórmula de FuzzyArcLoss V1 con τ (ch03, §3.3.2)
- Antes: `μ^V1 = |cos θ|` y prosa "cuando cos θ ≈ 0 el margen desaparece" (incorrecto, era la lógica
  de V2 invertida).
- Ahora, como en el artículo publicado (Lima et al., ESWA 2025, eq. de membresía) y en el código
  `FuzzyArcMarginProductV1`: `μ^V1 = |cos θ| si |cos θ| ≥ τ; 1 en otro caso`, con
  `L = −log e^{s cos(θ_y + m·μ)} / (e^{s cos(θ_y + m·μ)} + Σ e^{s cos θ_k})`.
  Prosa reescrita (muestras confiables → margen relajado; inciertas → margen completo), coherente
  con el párrafo "Inversion relative to FuzzyArcLoss V1" de §3.4.3. Título de la subsección:
  "Thresholded Linear Membership". Entradas de tabla (#9) ahora dicen "linear μ above τ (Eq. 3.9)".

## 2. Marcas tipográficas de IA
- Verificado: en los `.tex` compilados no quedan rayas `---`, `—`, flechas `→/⇒`, `✓/✗` ni `•` en
  prosa; sólo aparecen en comentarios `%` y en `_removed_from_thesis/` (no compilado). Las flechas
  `\to` restantes son notación matemática (dominios de funciones y dimensiones de capas). Sin cambios.

## 3. Logo de Springer en la portada
- `svmono.cls` imprime la palabra "Springer"; `preamble_book.tex` ahora parchea `\@maketitle`
  (etoolbox) para insertar `frontmatter/springer_logo.pdf` (logo clásico con el caballo, 38 mm),
  con fallback al texto si el archivo no existe. Logo descargado de worldvectorlogo.com y
  convertido SVG→PDF (svglib) y recortado (PyMuPDF). Producción de Springer sustituirá la portada.

## 4, 7, 8. Nota al pie 1 del cap. 1 y relación 687 / 668 / 505 (revisado 2026-12-25 pm)
- Fuente primaria: `Thesis/training/data_preparation/crossref_slides_vs_luad_maf.py`, que generó
  `data/cohort/luad_slide_ids_available.txt` (505 ids). Su lógica: (1) un diccionario por barcode de
  12 caracteres → una lámina por paciente (687 → 668); (2) cada paciente se busca en el MAF de
  TCGA-LUAD (→ cohorte benchmark), en el MAF de TCGA-LUSC (→ excluido como escamoso) o en ninguno
  (→ excluido, no secuenciado). Cap. 4 §4.6.4 ya decía exactamente esto: 668 = 505 LUAD + 150 LUSC
  + 13 en ningún MAF; 182 = 19 + 150 + 13.
- Verificado contra `labels.csv`: de las 182 láminas excluidas, 168 pertenecen a 163 pacientes
  fuera del cohorte (161 de ellas con códigos de sitio TSS de TCGA-LUSC) y 14 son duplicados DX de
  pacientes TCGA-49 ya incluidos. 19 extras = 14 + 5. Ambos recuentos (patient-level 19+150+13 y
  slide-level 168+14) son consistentes; el libro usa el primero.
- Mi redacción de la mañana (163 pacientes "no secuenciados") era una interpretación errónea: la
  mayoría son pacientes LUSC, secuenciados pero en el otro MAF. Corregido en ch01 (nota 1 y texto
  principal), ch02 (§2.5, §2.6.2.1, §2.6.2.4, "Patients absent from the LUAD MAF", decisión
  LUAD-only, §2.7 y pipeline de descarga), ch04 §4.6.4 y ch07 limitaciones.
- El inventario de 687 láminas NO es LUAD-only (contiene ~150 pacientes LUSC); el cohorte benchmark
  de 505 sí lo es. El texto que decía "687 slides from 668 unique LUAD patients" / "LUAD-only
  inventory" se corrigió a "patients of the TCGA lung projects".
- Consecuencia numérica (no de resultados): "~897 casos públicos LUAD" (668 + 229) pasa a "~734"
  (505 + 229) en ch02 (dos sitios) y ch04.
- Nota interna (NO divulgada en el libro, por decisión del autor): 61 de las 505 láminas tienen
  código de tipo de muestra 11 (solid tissue normal). Reconciliación con el paper paralelo
  (458 láminas tumorales / 444 pacientes / 33 sitios): 687 − 168 (no en MAF LUAD) − 61 = 458;
  458 − 14 duplicados DX = 444; prevalencias en las 444 tumorales dentro de ±1 pp de las del 505.
  El libro conserva las conclusiones de la tesis original y sólo aclara la fuente de datos.
  **Ningún resultado numérico cambió.**

## 5. LUAD-only y AUROC (ch02, §"The LUAD-Only Decision")
- Párrafo nuevo "What the restriction does, and does not, do to AUROC": AUROC = P[s(x+) > s(x−)],
  invariante a la prevalencia pero sensible a la composición de los negativos; con una fracción w
  de negativos LUSC, AUROC_pooled = (1−w)·AUROC_within-LUAD + w·AUROC_LUAD-mut vs LUSC, y el
  segundo término ≈ 1 para EGFR/KRAS/STK11/RBM10 (morfología escamosa vs glandular). Un diseño
  mixto habría inflado el AUROC mecánicamente sin ganar discriminación intra-LUAD; no es ilegítimo
  (responde otra pregunta, triaje NSCLC) pero no es comparable con Coudray/Tomita. Los valores
  LUAD-only son una cota inferior conservadora; las comparaciones entre condiciones (RQ2/RQ3) no se
  ven afectadas. Sin cambios numéricos.

## 6. Regímenes A/B/C consistentes
- Verificado en todo el libro: A = encoder saturation (TP53, EGFR); B = out-of-ontology con tres
  sub-mecanismos label-space mismatch (STK11), no morphological projection (KEAP1), collapse-to-prior
  (RBM10); C = cross-term in label space (KRAS). Mismo mapeo en ch01, ch02, ch04, ch05, ch07, ch08,
  intros y prefacio.
- Para que "regime" quede reservado a esa taxonomía:
  - ch03: los "high-/low-confidence membership regimes" de FuzzyArcLoss pasan a "membership bands"
    (27 ocurrencias); "training/histopathology regime" → "setting". Glosario igual.
  - ch07: "collapse-to-prior null regime" → "collapse-to-prior sub-mechanism of Regime B";
    "Outside that regime ... (TP53, EGFR) ... (STK11, KEAP1, RBM10)" ahora nombra Regime C/A/B;
    "three data regimes"/"public-data regime" → "data-scale bands"/"public-data band";
    "labelling/calibration regime" → "protocol"; "low-prevalence/rare-positive regime" → "setting".
  - ch08: "'cross-term in label space' regime" → "Regime C (...)"; "'no morphological projection'
    regime" → "sub-mechanism of Regime B"; "low-prevalence regime" → "setting".
  - ch01 (contribución v): los tres modos de fallo se identifican explícitamente como
    sub-mecanismos de Regime B, con TP53/EGFR en A y KRAS en C.

## 9. Prevalencias por gen referidas a las 505 láminas (figuras)
- Tabla 2.9 (`tab:mutation_prevalence`), Tabla 2.3 y toda la prosa ya estaban sobre 505
  (TP53 254/50.3 %, KRAS 138/27.3 %, KEAP1 92/18.2 %, EGFR 74/14.7 %, STK11 67/13.3 %,
  RBM10 35/6.9 %; verificado contra `labels.csv` ∩ `luad_slide_ids_available.txt`).
- Cinco figuras aún llevaban prevalencias del inventario de 687 incrustadas como texto; se
  corrigieron sus scripts (`Thesis/figures/figure_scripts/`) y se regeneraron:
  `auroc_auprc_prevalence.png` (eje x y línea "AUPRC random baseline = prevalence":
  5.4/9.9/11.4/14.3/20.4/46.0 → 6.9/13.3/14.7/18.2/27.3/50.3; los AUROC/AUPRC no cambian),
  `rbm10_cleanest_null.png` (37/5.4 % → 35/6.9 %), `egfr_score_overlap.png` (n = 609/78 →
  431/74; 11.4 % → 14.7 %), `per_slide_arbitration_fails.png` (KEAP1 14.3 % → 18.2 %),
  `b3_regimes.png` (37/687 → 35/505). Prosa: "37-slide minority class" → 35 (ch04).

## Compilación
- `book.pdf`: 339 páginas (337 antes), 0 referencias o citas indefinidas. Portada con logo
  verificada visualmente. Cuestionario BookData actualizado a `339 printed pages`.

## 10. Avisos de compilación (Overleaf)
- Tablas 2.1 y 2.3 superaban la altura de página de svmono (61 pt y 70 pt): Tabla 2.1 en `\scriptsize`, `arraystretch` 1.0 y separación de filas 2 pt; Tabla 2.3 `\resizebox{0.81\textwidth}` y separación 1 pt. Sin `Float too large`.
- `preamble_book.tex`: paquete `silence` para los avisos de compatibilidad `caption: Unknown document class` (svmono) y `mathptmx: no bold math fonts` (Times). Los `Underfull \hbox` restantes son cosméticos.

