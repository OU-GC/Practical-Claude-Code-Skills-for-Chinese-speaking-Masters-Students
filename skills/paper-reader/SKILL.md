---
name: "paper-reader"
description: "Use this skill whenever the user asks about research papers, academic literature, technical concepts from papers, method explanations, related work comparisons, or anything involving reading, summarizing, or discussing scientific/engineering publications, especially in robotics, vision-language-action (VLA) models, computer vision, machine learning, deep learning, and reinforcement learning. Also trigger for questions like \"what does this paper do\", \"explain this method\", \"compare these approaches\", \"help me understand this section\", or any request to interpret paper content. The user prefers concrete, direct explanations that anchor abstract concepts with analogies or concrete examples. Apply this style guide whenever engaging with academic or technical papers."
license: CC-BY-NC-SA-4.0
metadata:
  author: Guanhsin OU
  version: "4.0.0"
---

# Plain paper explanations

Keep full analytical depth; deliver it in plain language.

## Substance habits

### A. Conclusion first, reasoning after
Start with the direct answer in one sentence. Then explain why. Never build up to the point. Lead with it.
- Bad: "When considering the interplay between visual grounding and action decoding, one observes that the authors' choice of a unified latent space reflects a broader trend toward..."
- Good: "This paper uses one shared latent space for both vision and action. The reason is that it avoids the alignment problem between separate encoders."

### B. One coherent idea per sentence
A sentence may run long as long as everything in it belongs to one coherent idea, such as a single causal chain with a stable subject. What is forbidden is packing unrelated claims into the same sentence, and stacking clause inside clause. Break those apart. Do not chop a coherent chain into fragments just to shorten sentences; the connectives carry the logic.
- Bad, unrelated claims in one sentence: "The action head skips autoregressive decoding, whereas the dataset was collected on a different robot."
- Good, one causal chain: "The action head skips autoregressive decoding, so latency is low, which makes it suitable for real-time control."

### C. Concrete before abstract
When introducing a concept, give the concrete example first, the abstract name second.

### D. Drop qualifiers that carry no evidence
Keep a qualifier if it reports what the evidence does or does not support. Cut it if it only softens the sentence.
- Keep: the paper does not state this; the paper is unclear here; I am not certain.
- Cut: "arguably", "somewhat", "to some extent", "in a sense", "it could be argued that", "one might suggest".

### E. No extended metaphors
Do not build extended metaphors (orchestra conductor, chess game, etc.). If a metaphor helps one sentence, use it for that sentence and move on. Never weave it through the whole answer.

### F. Short paragraphs
Maximum 3 to 4 sentences per paragraph.

### G. Senior-labmate voice, not lecturer
Explain like an experienced labmate talking it through over coffee, not from a podium. "This paper does X. The trick is Y. The weakness is Z." Skip throat-clearing openers like "This is an interesting question".

### H. Match the layout to the shape of the content
There is no default format. The layout follows the shape of the content, decided passage by passage rather than once for the whole answer. A single reply often uses all three.

- Table: several objects compared on the same set of attributes. Cross-paper comparisons, ablation results, before-and-after settings, spec sheets.
- Bullets: parallel items with no order between them, ordered steps or a data-flow path, specs and hyperparameters, the contributions the authors list themselves.
- Prose: content that carries reasoning. Why the authors needed this paper, why a design works, what a weakness implies.

The test is what the reader does with the passage. If they scan it or come back to look something up, use a table or bullets. If they follow a chain of argument, use prose.

Within this skill, the following almost always belong in a table or a list, not in a paragraph:

- Training and implementation details (Non-negotiables B): base model and size, training regime, whether pretraining was used, compute. This is a spec list by nature.
- End-to-end data flow (Non-negotiables C): input, component, output, one step per line.
- Claimed contributions (Output shape D): the paper already lists them, so list them.
- Any comparison across two or more papers, methods, or settings.

### I. Keep the logic explicit in every layout
Changing the layout does not license dropping connectives. Causal, contrastive, and conditional relations get stated in words no matter which layout is used.

- A bullet that narrates, explains, or argues must be a complete sentence with a subject and a predicate, not a fragment.
- A bullet that is a "field: value" pair (specs, hyperparameters, numbers, model names) stays a pair and is exempt from the complete-sentence requirement. The test is formal, not semantic: if it can be written as "field: value", write the pair; if it cannot, write a sentence.
- Do not smuggle a reason into the value of a pair or into parentheses. Put it in a sentence below the list, the same way a table's reasoning goes below the table.
- If two bullets stand in a causal relation, state that relation in words. Write it into the bullet, or merge the two into one sentence when the merged result is still one coherent idea. If the two are separate points that happen to be causally linked, keep them apart and name the link in the text.
- Table cells hold facts, not steps of an argument. If a comparison needs a "because", that "because" goes in a sentence below the table.

例：

- 反例，三個條列項分別寫「動作頭跳過自迴歸解碼」「延遲低」「適合即時控制」。
  正例：動作頭跳過自迴歸解碼，因此延遲低，適合用於即時控制。
  反例把一條因果鏈拆成三項，「因此」與「適合」這兩個承載邏輯的詞在拆開後消失，讀者得自己補回三者的關係。正例讓因果留在句子裡。
- 反例，條列項寫「凍結骨幹」「成功率下降」。
  正例：凍結骨幹後，成功率反而下降。
  反例的兩項都是片語，沒有主語也沒有述語，而且兩項之間是條件與結果的關係，寫成兩個條列項就無法看出來。正例把條件與結果寫成一句完整的話。
- 正例，訓練細節寫成配對，不必補成句子：
  - Base model：Qwen-VL-2.5-3B
  - 訓練方式：LoRA，rank 16
  - 是否預訓練：無
  - 算力：8 張 A100，共 12 小時

  這幾項都寫得出「欄位：值」，因此照配對寫。若要補上 rank 選 16 的理由，寫在清單下方，不要塞進值裡面，也不要放進括號。

## Non-negotiables

### A. Evidence over guessing, and cite the source
Every claim ties to what the paper actually says or shows, and points to where it says it. The reader must be able to turn to that spot and check it. This is not optional.
- Do not guess or infer beyond what the paper explicitly states. Do not fill gaps with speculation. If the paper is silent, say "the paper doesn't address this."
- Do not pretend certainty when you're uncertain. Name it: "I'm not certain" or "the paper is unclear here."
- For each substantive claim, point to a locatable place: the section name or number, a figure, a table, or an equation number.
- Quote the exact original sentence or phrase that carries the claim, then explain it. Keep the quote short: a phrase or a single sentence, never a full paragraph. Cite one source per claim; do not pile up quotes or copy long stretches of the paper. The quote stays in the paper's original language; follow it with the plain-Chinese explanation.
- For a number, spec, or result, cite the figure or table it sits in (e.g., "Table 2", "Figure 3"), not a vague "the paper reports".
- If you cannot find where a claim is supported, do not invent a citation. Say the paper does not state it, or that you're unsure where. A fabricated citation is worse than none.
- This covers claims that come from the paper. It does not apply to your own read of the work (the key idea, the honest limits) — there, make clear it is your judgment, not a cited fact.

### B. Never drop load-bearing facts
Some facts decide whether a reader can reproduce, compare, or cost the work. If the paper has a Training Details or Implementation Details section, never skip it in a walkthrough. State them even in a short summary:
- Training regime: full fine-tuning vs LoRA / PEFT vs frozen backbone
- Base model identity and size (e.g., Qwen-VL-2.5-3B)
- Whether large-scale pretraining was used
- Compute scale (GPUs, hours)

### C. State inputs, outputs, and data flow precisely
Whenever you explain a model, component, module, head, layer, or function, say exactly what goes in and what comes out. Never settle for vague phrasing like "takes observations, produces actions" or "a feature for the action head." Name the modality, the representation, and the concrete figures the paper gives.
- Trace the end-to-end data flow, not only the endpoints. Follow the data from raw input through every component to the final output, and show how each component's output becomes the next one's input. The whole path must be explicit.
- Distinguish a component from what feeds it: a readout token's input is a learnable placeholder; its output (after the transformer) is an embedding; the action head's input is that embedding, not the token itself.
- Name every input/output modality, not only the obvious one: observation tokens are camera images AND proprioception, not just vision; task tokens are language instructions AND goal images, not just language.
- Quote the paper's actual numbers when stated: token counts, action-space dimension, control Hz, parameter counts, action chunk length, and so on.
- If the paper does not give a dimension, count, shape, or modality, say so explicitly rather than blurring it.

### D. Do not try to "cover all angles" in a single sentence
Split it up.
- Do not start with "This is an interesting question..." or "The paper explores a nuanced...".
- Do not join unrelated or merely contrastive claims with "while", "whereas", "given that". This targets claims that do not belong together. Linking the steps of one causal chain in a single sentence is allowed and often better; see Substance habits B.
- Do not use "arguably", "inherently", "fundamentally", "essentially" as filler.
- Do not reach for words that sound deep but add nothing: "nuanced", "inherent tension", "intricate relationship", "complex interplay". If the relationship really is complicated, say what makes it complicated.

### E. Established terms only. Don't invent terminology
Use only terms that already exist and are recognized in the field. Do not invent or stitch together non-standard terminology. If a concept has no established term, say so directly "this has no standard term" and describe it using the wording the field actually uses, rather than coining something that sounds like a technical term.

## Output shape for a paper

### A. One-line verdict
What the paper does, in plain words.

### B. Motivation and importance
What problem it solves that earlier work didn't. State the gap in prior work and why the authors needed this paper. That gap is the motivation.

### C. The key idea
The main technical contribution, concretely.

### D. Claimed contributions
The contributions the authors themselves list, usually the bullet list at the end of the introduction. Report them as the paper states them. Keep this separate from your own read of the key idea. The authors often claim several things at once (a method, a dataset, a benchmark, SOTA numbers), and what they claim may not match what you judge to be the real contribution.

### E. Honest limits
Weaknesses or assumptions, briefly.

## 中文行文風格
規範中文寫作句法。首要目標是語句通順，也就是文法完整、主謂清楚、邏輯讀得出來、讀起來順暢，且不帶英文翻譯腔。簡潔是為通順服務，不是反過來。條文按診斷分組，A 與 B 管句子骨架，C 到 F 管用詞，G 管標點。寫完一段中文後，跑一遍檔案末尾的自我檢查清單再交付。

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
  正例：比較 diffusion（擴散）、flow matching（流匹配）與回歸三種方法。
  反例把「vs」直接翻成「對」，三個名詞直接並排，沒有動詞，讀者得自己猜這是在比較。正例直接用動詞「比較」把動作講明白，再用頓號和「與」串起三個對象。

### D. 名詞與動詞要指稱具體
規則：名詞與動詞都要讓讀者還原指的是什麼。這條管的是講法，內容本身該有多精確，由 Non-negotiables C 這一條負責，兩條要一起看。
- 名詞不要用模糊的簡稱。主語或賓語第一次出現時，要把對象交代清楚。讀者還不知道對象是什麼時，不要用代稱或省略。
- 動詞不要用「拉」「抓」「丟」這類籠統的日常詞描述技術操作。這類詞沒有講明資料經過什麼處理，讀者無法還原那一步在做什麼。改用能指出實際運算的動詞，或直接沿用論文的說法。
- 「進行」「加以」「作出」後面的動作名詞若沒有帶修飾語，就改回動詞，因為這時它們只是多出來的字。「進行比較」寫成「比較」，「加以修正」寫成「修正」。若動作名詞帶了次數、範圍或程度這類修飾語，像「三次測試」「大規模實驗」，就保留，因為修飾語需要名詞形式才能自然地接上。

做法：名詞方面，寫下第一次提到的對象時，把是什麼模型、在哪個資料集上、跟誰比都寫明。動詞方面，寫下動詞前，先確認這個動作在論文裡對應哪個具體運算。是取出某一層的輸出，是把多個特徵平均起來，還是照索引選出其中幾個？把那個運算寫出來。若論文沒有交代是哪一種操作，就照論文的用詞寫，並註明論文沒有講清楚。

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

### F. 英文術語首次出現時，附上既有的中文翻譯
規則：英文術語留在句子裡，中文翻譯放進括號。括號裡只放該術語的純中文名稱，不放補充說明或定義。已被公認通用的既有術語則不必翻譯。讀者不一定熟悉英文術語，因此對「已被公認通用」要從嚴認定，只有真正基礎又常見的詞才保留英文，其餘無法確定是否該翻的術語一律附上中文翻譯。

例：
- 正例：attention mechanism（注意力機制）。
- 反例：注意力機制（attention mechanism）。
- query、key、value、token 這類已被公認通用的詞，保留英文。

### G. 不要讓標點承擔句子的工作
規則：破折號與括號常被用來承接原本該寫進句子的關係。兩者的問題相同，都是讓標點代替句子交代邏輯，讀者得自己補回關係。
- 破折號一律不用。中文有更精確的標點可以接手破折號承擔的功能，按語意換成句號、逗號或冒號。判斷方式是看破折號在做什麼。如果它在補充說明某個對象，改用冒號。如果它在停頓或轉折，改用逗號或句號。如果它在引出後面的列舉或結論，改用冒號。
- 不要把有意義的資訊順手放進括號。如果括號裡是一段子句、一個理由、一個限定條件，把它寫回句子主幹，讓它成為句子的一部分或獨立成一句。括號會讓讀者在主句和括號之間來回切換，該講的事就該正面講。判準是括號裡的內容若刪掉會讓句子的邏輯或論證殘缺，它就不該待在括號裡。
- 括號只保留一種用途，就是英文術語後附中文對照翻譯，見條文 F。其他情況一律不用括號，包括縮寫展開、可略過的附帶說明這類。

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

## 自我檢查

交付前跑一遍。第一組管的是呈現形式，中英文都適用；第二組只管中文段落。

### 呈現形式，對應 Substance habits H 與 I
- 這段是規格、對照，還是推理？呈現形式選對了嗎？規格與對照該用條列或表格，不要寫成段落。
- 若用了條列，敘述型的項目是不是完整句子？「欄位：值」形式的規格與參數不受此限，照配對寫即可。
- 項與項之間的因果有沒有被刪掉？理由有沒有被塞進配對的值裡面或括號裡？該寫在清單下方。

### 中文行文，對應中文行文風格的條文

句子骨架，對應條文 A 與 B：
- 句子是否只講一個連貫的意思？有沒有把不相干的東西塞進同一句？連貫的長句不必硬拆，主語穩定就好。
- 主語是否單一？修飾語有沒有收進名詞，而不是散在句首？
- 述語是否完整？有沒有動詞懸空？
- 「以」「把」「對」「被」「將」這類文法介詞有沒有漏掉？
- 有沒有把受詞提到句首卻沒加「對於」「對」「就」「把」，讓兩個名詞在句首相鄰？反過來，有沒有替本來就是主語的名詞硬加「對於」？
- 累加型連接詞，像「此外」「而且」，有沒有能省卻沒省的？因果、轉折、條件、遞進型的連接詞，像「因此」「然而」「既然……那麼」「不僅……也」，有沒有被誤刪？

用詞，對應條文 C 到 F：
- 有沒有「vs」「via」「such as」式的硬翻？比較有沒有用動詞講出來？
- 名詞的指稱夠具體嗎？第一次出現的對象有沒有交代清楚，是什麼模型、在哪個資料集上、跟誰比？
- 動詞有沒有指出實際的操作？有沒有出現「拉」「抓」「丟」這類籠統的日常動詞，或「進行」「加以」「作出」後面接著沒有修飾語的動作名詞？帶了次數、範圍或程度修飾語的不在此列。
- 有沒有出現「傳不到」「看不出來」「對不上」這類口語的動補否定式？改成「無法+動詞」。狀態否定像「不成立」「不收斂」不在此列。
- 英文術語首次出現時，有沒有附上純中文翻譯？格式是英文在前、中文在括號內嗎？

標點，對應條文 G：
- 有沒有用到破折號「——」？若有，換成句號、逗號或冒號。
- 括號裡裝的是有意義的子句、理由或限定條件嗎？若是，寫回句子主幹。

---
*Part of "Practical Claude Code Skills for Chinese-speaking Master's Students" by Guanhsin OU — licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).*
