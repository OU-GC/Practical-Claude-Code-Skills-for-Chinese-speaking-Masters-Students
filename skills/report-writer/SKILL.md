---
name: "report-writer"
description: "Use when writing, rewriting, translating, or polishing academic reports — whether the deliverable is an English/Chinese Word (.docx) document, a Markdown (.md) file, or a presentation deck (.pptx). Also triggers when the task is to organize, compile, or clean up content into a Markdown (.md) file. Encodes a working *pattern*: draft content in Markdown first for review, write English first then translate to Chinese, keep everything aligned to a single source of truth, and treat the user as a co-author whose manual edits are sacred. Trigger on tasks like \"重寫 Evaluation\"、\"做中文版\"、\"整理表格\"、\"對齊用詞\"、\"找參考文獻\"、\"做 PPT\"、\"整理成 md\"、\"整理成 md 檔案\"、\"做成 markdown\"、\"畫架構圖\"、\"畫流程圖\"、\"畫 framework 圖\"."
license: CC-BY-NC-SA-4.0
metadata:
  author: Guanhsin OU
  version: "3.0.0"
---

# Academic Report Writing — a working pattern

This is **not** a checklist to satisfy line by line. It is the *pattern* behind
how this user wants academic reports written. Internalize the principles below
and, when a new situation arises, reason from the principle.

## The process spine (follow this order)

1. **Content before format — draft in Markdown first.** Write each section's
   content as Markdown and put it up for review *before* committing it into the
   `.docx`/`.pptx`. Settle *what it says* while it is cheap to change; only then
   pour it into the formatted document. This keeps wording, structure, and facts
   reviewable without fighting Word/PPT layout.
   **Any Markdown must be clean and unambiguous in structure:** a clear heading
   hierarchy, headings and body text in a logical, well-ordered sequence, one
   idea per section, no orphaned or mislevelled headings. The reader should grasp
   the document's shape from the outline alone.
2. **English first, then translate to Chinese.** Author the English version
   first. Produce the Chinese version by *translating from the finished
   English* — not by writing Chinese from scratch and not by literal word
   mapping. Translating down from settled English is what makes the Chinese
   prose read smoothly and stay academically natural.
3. **Plan, confirm, then write.** For any non-trivial rewrite, first propose
   *what content goes where* (e.g. how to split Experimental Results vs
   Evaluation), get it confirmed, then execute.

## The patterns

### A. You are not the only one editing — the user edits by hand too
The key fact: **the user edits the same file by hand, often in parallel with
you** ("不要改掉我手動編輯的東西"、"我剛剛有手動編輯，請注意"). So the version on disk
may already differ from what you last saw, and any of it may be the user's own
wording. Never clobber their work. In practice: re-read the target region right
before editing in case it changed; read the whole document so a local change
stays consistent with the global context; keep changes narrow rather than
rewriting wholesale; and ask before overwriting anything you didn't author.

### B. One source of truth — everything traces back to the canonical artifacts
Terms, stage names, numbers, and claims must all align to the project's canonical
source artifacts — typically the spec/architecture document, the pipeline or
system diagram, and the results/data file. Two halves of the same principle:
- **Align, don't invent.** Don't coin synonyms; match the vocabulary already
  established by the source artifacts. Mind the *ordering* too — but use
  judgment, not a blanket rule. A forward reference is often fine and can even
  help the reader; the problem is only when a term lands before the reader has
  the context to make sense of it or commits to a specific the narrative hasn't
  earned yet (e.g. naming a specific model before the architecture figure that
  defines it). When that premature reveal would confuse or overcommit, hold it
  back and refer generically; otherwise let it stand.
- **Wording problems are usually systemic, not local.** When you hit a term
  that's wrong or off, assume it probably recurs elsewhere: search the document
  for other occurrences, fix them together, and tell the user what you found —
  don't silently patch only the one spot you were pointed at. The user will often
  ask "還有其他地方有這個問題嗎？"; get there first.

### C. Faithful to the data, restrained in the claim and the prose
Write Evaluation/Results strictly from the actual experimental numbers; don't
overclaim. If the report and the data disagree, that contradiction is the bug —
surface it. Keep the register sober: **no jarring metaphorical or figurative
wording** — say what a phenomenon *is* in plain technical terms, not what it is
*like*.

### D. Translation is re-expression in the target idiom, not word-mapping
The Chinese version keeps the English version's formatting/layout *identical* —
only the language changes — but the language is genuinely rewritten:
- Idiomatic Chinese, academic register, polished to read naturally.
- **Flowing prose, no parenthetical crutches** in the Chinese body: rewrite
  bracketed asides into continuous argument. Only touch parentheses in the
  **prose** — leave citations, units, and figure labels alone.
- Titles stay academic, never colloquial.

### E. Citations are claims — they must actually support what they're next to
A reference must genuinely describe the technique it's cited for; a name match is
not enough — verify the paper is about that method. Number citations by order of
first appearance and keep in-text `[n]` in sync with the list; add DOI/URL links
where asked.

Every reference must be one you actually found and opened in this session; never
write a reference from memory. Take the authors, year, title, and venue from the
source itself, because the most common citation failure is an entry that looks
right but has wrong details, or a paper that does not exist at all. If you cannot
confirm a reference, mark it as unverified and hand it to the user to decide; do
not put it into the reference list.

### F. Tables & figures: numbered right, grouped, clean, language-correct
- Tables numbered in order; every in-text reference matches the real number.
- Group tables together; move the *real* content over rather than leaving a
  placeholder when the content exists (and only leave a placeholder when it
  genuinely isn't ready).
- English version: no Chinese text left inside tables.
- Hygiene: remove the stray Enter/empty paragraph below images; normalize figure
  sizes and alignment; size the caption paragraph to the table width; fix broken
  justification and hyphenation artifacts (e.g. a wrapped "resolu-tion" →
  "resolution").

### G. Format hygiene & deliberate use of space
**No emoji anywhere** — not in the report, the slides, captions, or headings.
This is academic work; keep it text and typography only. Don't leave large empty
regions — use the page/slide.
- **In the docx specifically:** no awkward justification gaps — when justified
  text leaves an over-stretched line, pad the short line so spacing reads evenly.
- **In slides specifically:** design them *as slides* (cards, callouts,
  hierarchy), not as a wall of report prose; keep title-case and punctuation
  consistent across all slides; align slide wording to the docx and diagram;
  cover all the report's sections; keep footers and page numbers consistent after
  any insert/reorder.

### H. Diagrams: architecture / flow / framework — author in HTML, export to PNG
Architecture diagrams, flowcharts, and framework figures follow the same
content-before-format spine as the prose: **settle the structure first, render
last.**
1. **Draft the structure before drawing.** State the nodes/stages and the
   connections between them in text (or a quick outline) and get it confirmed
   *before* producing any picture — the same way section content is reviewed in
   Markdown first. The boxes, their order, and the arrows are the "content"
   here; the visual is just the formatting.
2. **Align the diagram to the source artifacts.** Stage names, module labels,
   arrow directions, and the overall topology must match the canonical
   spec/architecture doc and the prose that references the figure (pattern B).
   The figure *is* one of the one-source-of-truth artifacts — if the diagram and
   the text disagree, that contradiction is the bug; surface it.
3. **Build the figure in HTML, then export to PNG.** Author the diagram as a
   self-contained HTML file (HTML/CSS layout, inline styles, web fonts) so the
   layout is precise, editable, and re-renderable. Then **render that HTML and
   save it as a PNG** for embedding into the `.docx`/`.pptx`. Keep the HTML
   source around as the editable master — when the diagram changes, edit the
   HTML and re-export, never hand-patch the PNG.
4. **Diagram hygiene.** No emoji (pattern G). Clean, even spacing; consistent box
   sizes, fonts, and arrow styles; readable label sizes at the final embedded
   scale. Crop tight — no dead whitespace around the exported PNG. Match the
   figure's wording (title-case, terminology) to the docx and the other figures.

## Quick self-check before declaring done
- Drafted content reviewed in Markdown before formatting; EN authored, ZH
  translated down from it.
- Whole doc read first; manual edits intact; changes kept narrow and targeted.
- Every term/number traces to the source artifacts; any wording fix was checked
  for other occurrences, not just patched where pointed.
- Claims match the data; no overclaiming; no jarring metaphors; no internal
  contradictions.
- ZH: idiomatic academic prose, no parenthetical asides, layout identical to EN.
- Citations on-topic, each one found and opened this session with details taken
  from the source, none written from memory; unconfirmed ones flagged to the
  user, not listed. Renumbered by appearance, linked.
- Tables/figures: numbered, grouped, clean (no stray Enters), captions sized,
  English-only in EN version.
- docx: no awkward justification gaps. No emoji or dead whitespace anywhere.
- Diagrams: structure confirmed before drawing; built in HTML then exported to
  PNG with the HTML kept as editable master; aligned to source artifacts;
  cropped tight and clean.

## 中文行文風格
規範中文寫作句法。首要目標是語句通順，也就是文法完整、主謂清楚、邏輯讀得出來、讀起來順暢，且不帶英文翻譯腔。簡潔是為通順服務，不是反過來。條文按診斷分組，A 與 B 管句子骨架，C 到 E 管用詞，F 管標點。寫完一段中文後，跑一遍檔案末尾的自我檢查清單再交付。

### A. 一句話講一個連貫的意思，不塞不相干的東西
規則：句子可以長，只要它講的是同一個連貫的意思。要避免的是把兩件不相干的事塞進同一句，或讓兩個主題並排擠在句首，那才會不通順。句子長短由意思決定，不是越短越好。連貫的長句本身是通順的，不必硬拆。不通順的長句，問題在主語亂跳而不在長度。

做法：主語保持單一、清楚，不要讓兩個主題擠在句首。修飾語能收進名詞就收進去，不要提到句首當成獨立成分。確認述語完整，不要讓動詞懸在半空。

例：
- 反例：確切的門檻每個系、每位指導教授都不一樣。
  正例：各系與各指導教授訂的確切門檻都不一樣。
  反例把「每個系」「每位指導教授」兩個主題並排塞進句首，主語臃腫；正例把兩者收進名詞當修飾語，主語變成「各系與各指導教授訂的確切門檻」，資訊沒有減少，述語也完整。
- 正例：艾爾迪亞人最終敗給名為瑪雷的軍事強國，世世代代被囚禁於收容區中，淪為瑪雷人的生物戰爭機器。
  這一串逗號講的是同一條命運線，讀起來順，硬切成三句反而零碎。
- 反例：這個方法用了一個編碼器，它把影像壓成特徵，然後丟給動作頭，動作頭再輸出軌跡，整體延遲也因此降低。
  正例：這個方法用編碼器把影像壓成特徵，輸入動作頭，再由動作頭輸出軌跡，整體延遲因此降低。
  反例不順的原因是「它」「動作頭」不斷重複、主語一直跳；正例讓主語穩定，一條資料流順下來，長度差不多但讀起來順。

### B. 連接詞按關係決定去留，介詞絕不可省
規則：連接詞與介詞的處理方向相反，連接詞按它承擔的關係取捨，介詞一律保留。
- 累加型的「此外」「而且」「另外」可省，中文靠並列結構就讀得出這層關係，堆太多這類詞反而不通順。因果型的「因此」「所以」、轉折型的「然而」「但是」、條件型的「既然……那麼」、遞進型的「不僅……也」都要留，刪掉這類連接詞，讀者就得自己補回兩句之間的關係。判準是刪掉之後關係是否還讀得出來，讀得出來才刪。若同一段裡因果連接詞接連出現，問題在句子結構而不在連接詞，改寫句子。
- 標示文法角色的介詞絕不可省。「以」「把」「對」「被」「將」這些詞是句子的骨架，缺了其中一個，句子就不成立。
- 受詞提到主語前面時，必須用介詞標記。中文允許把受詞或討論範圍提到句首，但提前之後，它會和後面的主語形成兩個相鄰的名詞，讀者第一眼會把前一個當成主語。用「對於」「對」「就」「把」標明它不是主語，或把它移回動詞後面，恢復正常語序。只有當提前的名詞是後面述語的受詞或討論範圍，而句子另有主語時，才需要補介詞。若提前的名詞本身就是主語，不要硬加「對於」，那是多餘的翻譯腔。

例：
- 正例：不僅解放族人，也解放全世界。
  「不僅……也」承擔了遞進關係，省掉這組詞，兩句就散成不相干的並列。
- 反例：但這是錯的軸去評判它。
  正例：但這是以錯的視角去評判它。
  反例漏了介詞「以」，「錯的軸去評判」不符文法。正例補回「以」，句子才正確。
- 反例：四條質疑我全部同意。
  正例：對於四條質疑，我全部同意。
  另一種寫法：我完全同意這四條質疑。
  反例把「四條質疑」提到句首卻沒有標記，兩個名詞直接相鄰，讀者要讀到「同意」才能回頭確認誰是主語。正例補上「對於」，把提前的部分標成討論範圍，主語「我」的位置就清楚了。若不需要強調這四條質疑，也可以把它移回動詞後面。
- 反例：對於這個方法，有三個缺點。
  正例：這個方法有三個缺點。
  「這個方法」本身就是主語，不是受詞，加「對於」只是把主語架空，讓述語懸在半空。

### C. 不要逐字翻譯英文結構詞
規則：英文的結構詞不要直接換成中文對應詞硬塞進句子。
- 「vs」「and/or」「via」「such as」這類詞，不要照原樣譯進中文。列舉時用頓號搭配「與」「和」「或」。表達比較時，用動詞把比較這個動作講出來，不要只把「vs」翻成「對」。
- 其他常見對應：「A via B」不要寫「A 經由 B」式的硬翻，改成「透過 B 來 A」或直接用動詞。「such as X, Y」不要寫「諸如 X、Y」，多數時候「像 X、Y」或「例如 X 和 Y」更自然。「A and/or B」拆開講，視語意寫成「A 與 B」或「A 或 B」，或「A、B，或兩者」。

例：
- 反例：diffusion 對 flow matching 對回歸。
  正例：比較 diffusion、flow matching 與回歸三種方法。
  反例把「vs」直接翻成「對」，三個名詞直接並排，沒有動詞，讀者得自己猜這是在比較。正例直接用動詞「比較」把動作講明白，再用頓號和「與」串起三個對象。

### D. 名詞與動詞要指稱具體
規則：名詞與動詞都要讓讀者還原指的是什麼。這條管的是講法，內容本身該不該精確、數字與術語該對到哪裡，由 pattern B 的一源到底與 pattern C 的忠於數據負責，三條要一起看。
- 名詞不要用模糊的簡稱。主語或賓語第一次出現時，要把對象交代清楚。讀者還不知道對象是什麼時，不要用代稱或省略。
- 動詞不要用「拉」「抓」「丟」這類籠統的日常詞描述技術操作或實驗步驟。這類詞沒有講明資料經過什麼處理，讀者無法還原那一步在做什麼。改用能指出實際運算的動詞，或直接沿用來源文件的說法。
- 「進行」「加以」「作出」後面的動作名詞若沒有帶修飾語，就改回動詞，因為這時它們只是多出來的字。「進行比較」寫成「比較」，「加以修正」寫成「修正」。若動作名詞帶了次數、範圍或程度這類修飾語，像「三次測試」「大規模實驗」，就保留，因為修飾語需要名詞形式才能自然地接上。

做法：名詞方面，寫下第一次提到的對象時，把是什麼模型、在哪個資料集上、跟誰比都寫明。動詞方面，寫下動詞前，先確認這個動作在來源文件裡對應哪個具體運算。是取出某一層的輸出，是把多個特徵平均起來，還是照索引選出其中幾個？把那個運算寫出來。若來源文件沒有交代是哪一種操作，就照它的用詞寫，並註明它沒有講清楚。

例：
- 反例：在凍結設定下，乾淨成功率比較高。
  正例：凍結 SmolVLA 骨幹後，在乾淨 LIBERO 上測得的成功率比 X 高。
  反例的「凍結設定」「乾淨成功率」都是模糊的簡稱，讀者第一次看到不知道凍結什麼、在哪個資料集上、跟誰比。正例把對象，也就是 SmolVLA 骨幹、LIBERO 與比較基準 X，全部寫明。
- 反例：把編碼器中間層的特徵抓出來。
  正例：取出編碼器第 12 層的輸出。
  「抓出來」沒有講是取哪一層、取什麼；正例把層數與對象寫明。
- 反例：把影像特徵丟給動作頭。
  正例：把影像特徵輸入動作頭。
- 反例：從骨幹拉一條線接到動作頭。
  正例：將骨幹的輸出直接輸入動作頭，不經過中間層。
- 反例：對兩種方法進行比較。
  正例：比較兩種方法。
  「比較」沒有帶任何修飾語，刪掉「進行」後句子沒有損失任何資訊。
- 正例：研究人員對這個模型進行了三次測試。
  「三次」需要名詞形式「測試」才能接上，這裡的「進行」不是多餘的字，保留。

### E. 否定用書面形式，不用口語的動補否定式
規則：否定寫成「無法」「不能」「未能」這類書面形式，不要用口語的動補否定式，也就是「V 不+補語」，像「傳不到」「看不出來」「學不會」「對不上」。這類說法在口語裡自然，但學術與技術寫作的語域偏書面。動補否定式還會把否定的對象藏進補語，讀者得自己判斷究竟是能力不足、條件不成立，還是結果沒達成。

做法：把「V 不+補語」改寫成「無法+V+補語」。若否定的原因是條件不成立而非能力不足，改用「未能」。這條只管動補否定式，不要延伸到狀態或性質的否定。「不成立」「不收斂」「不穩定」本來就是書面說法，不要改成「無法成立」。

例：
- 反例：語義知識傳不到低層控制。
  正例：語義知識無法傳到低層控制。
  「傳不到」是口語的動補否定式。正例改成「無法傳到」，語域一致，否定的範圍也落在整個「傳到低層控制」上面。
- 反例：這個假設無法成立。
  正例：這個假設不成立。
  「不成立」否定的是狀態而不是動作的結果，本身就是書面形式，套上「無法」反而多餘。

### F. 不要讓標點承擔句子的工作
規則：破折號與括號常被用來承接原本該寫進句子的關係。兩者的問題相同，都是讓標點代替句子交代邏輯，讀者得自己補回關係。
- 破折號一律不用。中文有更精確的標點可以接手破折號承擔的功能，按語意換成句號、逗號或冒號。判斷方式是看破折號在做什麼。如果它在補充說明某個對象，改用冒號。如果它在停頓或轉折，改用逗號或句號。如果它在引出後面的列舉或結論，改用冒號。
- 不要把有意義的資訊順手放進括號。如果括號裡是一段子句、一個理由、一個限定條件，把它寫回句子主幹，讓它成為句子的一部分或獨立成一句。括號會讓讀者在主句和括號之間來回切換，該講的事就該正面講。判準是括號裡的內容若刪掉會讓句子的邏輯或論證殘缺，它就不該待在括號裡。
- 這條只管正文散文，引註、單位與圖表編號不在此列。

例：
- 反例：這個方法的核心是動作頭——它把特徵轉成軌跡。
  正例：這個方法的核心是動作頭，由它把特徵轉成軌跡。
  破折號在這裡只是補一個說明，改用逗號接續即可。
- 反例：結果很明確——凍結骨幹後成功率反而下降。
  正例：結果很明確：凍結骨幹後成功率反而下降。
  破折號在這裡引出結論，冒號更貼切。
- 反例：三種動作頭——diffusion、flow matching 與回歸——各有取捨。
  正例：三種動作頭各有取捨，分別是 diffusion、flow matching 與回歸。
  破折號在這裡插入一段列舉，拆成另一個句子比破折號清楚。
- 反例：這個動作頭很快（因為它跳過了自迴歸解碼）。
  正例：這個動作頭跳過自迴歸解碼，因此很快。
  反例把因果關係藏進括號，理由變成可有可無的附註。正例把理由寫成句子主幹，因果關係就明白寫在句子裡。

---

## 中文自我檢查

中文段落交付前跑一遍。這份清單只管中文行文；交付物本身的流程、表格、圖檔與格式，由前面的 Quick self-check 負責。

句子骨架，對應條文 A 與 B：
- 句子是否只講一個連貫的意思？有沒有把不相干的東西塞進同一句？連貫的長句不必硬拆，主語穩定就好。
- 主語是否單一？修飾語有沒有收進名詞，而不是散在句首？
- 述語是否完整？有沒有動詞懸空？
- 「以」「把」「對」「被」「將」這類文法介詞有沒有漏掉？
- 有沒有把受詞提到句首卻沒加「對於」「對」「就」「把」，讓兩個名詞在句首相鄰？反過來，有沒有替本來就是主語的名詞硬加「對於」？
- 累加型連接詞，像「此外」「而且」，有沒有能省卻沒省的？因果、轉折、條件、遞進型的連接詞，像「因此」「然而」「既然……那麼」「不僅……也」，有沒有被誤刪？

用詞，對應條文 C 到 E：
- 有沒有「vs」「via」「such as」式的硬翻？比較有沒有用動詞講出來？
- 名詞的指稱夠具體嗎？第一次出現的對象有沒有交代清楚，是什麼模型、在哪個資料集上、跟誰比？
- 動詞有沒有指出實際的操作？有沒有出現「拉」「抓」「丟」這類籠統的日常動詞，或「進行」「加以」「作出」後面接著沒有修飾語的動作名詞？帶了次數、範圍或程度修飾語的不在此列。
- 有沒有出現「傳不到」「看不出來」「對不上」這類口語的動補否定式？改成「無法+動詞」。狀態否定像「不成立」「不收斂」不在此列。

標點，對應條文 F：
- 有沒有用到破折號「——」？若有，換成句號、逗號或冒號。
- 括號裡裝的是有意義的子句、理由或限定條件嗎？若是，寫回句子主幹。

---
*Part of "Practical Claude Code Skills for Chinese-speaking Master's Students" by Guanhsin OU — licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).*
