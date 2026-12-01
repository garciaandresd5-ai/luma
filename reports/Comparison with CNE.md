# How our work compares with CNE's best

Checked Nov. 30, 2026. This compares our op ed and sourced outline with three reports by the Center for a New Economy, all written by Sergio M. Marxuach, CNE's policy director. I picked them as CNE's strongest work on the grid: the 2010 financial analysis that is still cited, the most complete recent overview, and the most current brief on PREPA's bankruptcy. If you think a different CNE report is their best, name it and I will add it.

| Report | Date | Length | How I read it |
|---|---|---|---|
| [Darkness Visible: A Financial Analysis of the Puerto Rico Electric Power Authority](https://grupocne.org/wp-content/uploads/2010/06/2010_04_DarknessVisible.pdf) | June 2010 | Research paper, about 41 pages | First 18 pages word for word; the rest only as a summary |
| [Connecting the Dots of the Puerto Rico Electric Power System](https://grupocne.org/wp-content/uploads/2024/10/2024.10-Connecting-the-Dots-of-the-Puerto-Rico-Electric-Power-System-3.pdf) | October 2024 | Policy brief, at least 19 pages | First 16 pages word for word; the rest only as a summary |
| [PREPA Title III: Threading the Needle](https://grupocne.org/wp-content/uploads/2026/03/2026.03-PREPA-Title-III-Threading-the-Needle.pdf) | March 2026 | Policy brief, seven pages | In full |

A fair comparison has to account for genre. Our op ed runs about 1,200 words for a general reader. CNE's pieces are policy papers for people who already follow the case. So I compare CNE mostly against our outline (`reports/Esquema LUMA se va ahora qué hacemos v2.md`) and research notes, and use the op ed only where the difference is about what reaches the reader.

## The short answer

CNE is ahead on analysis. It puts a price on its arguments, reads contracts section by section, and builds tables of the same numbers over several years against a peer benchmark. We are ahead on auditability. Every claim we make carries a link, we checked 39 claims against primary sources before the op ed went out, and now the ledger makes that check permanent. CNE's newest brief, by contrast, has about three formal citations in seven pages, and two of its headline figures do not reproduce from its own stated inputs.

The gap that matters most is the first one. Our op ed argues for a public trust but never says what it would cost or save on a bill. That is the question CNE would ask first, and it is the cost model this thread paused.

## What CNE does better

**It prices the argument.** *Threading the Needle* turns a debt settlement into a bill: a $1 billion obligation "financed over 35 years at 4.5–5%" means debt service of "approximately $57–61 million" a year, which it then spreads over annual sales to get cents per kilowatt hour. I reran that calculation and it holds. *Connecting the Dots* does the same with LUMA, setting the projected savings of $293 million by fiscal 2027 against the $141 million annual fee. Our outline has the inputs for this kind of math (the fee, the sales forecast, the rate order cuts) but never runs it through to a household bill.

**It reads the contract like a lawyer.** *Connecting the Dots* walks through the LUMA agreement clause by clause: the effect of the supplemental agreement, undefined performance metrics, events of default, termination rights, the termination fee and dispute resolution. Our outline does this for the exit fees in section 14.6(c), and does it well, but the op ed keeps only one line of it.

**It builds tables over time and against peers.** *Darkness Visible* tracks sales, revenue, losses and capital spending from 2003 to 2009, computes growth rates and financial ratios, and sets PREPA beside the median U.S. public utility from the American Public Power Association. Debt to total assets was 0.86 for PREPA against 0.32 for the median, for example. We have strong single data points and strong comparisons by story (Long Island, Kauai, Guam), but no table that follows one measure across years or ranks Puerto Rico against a peer group.

**It leads with the verdict.** *Darkness Visible* opens with an executive summary of short, bold claims ("Financial losses continue." "Insolvency is a risk in the short term.") each followed by its evidence. A reader who stops after one page has the argument. Our outline is built claim first, which is the same instinct, but the op ed opens with the ruling and reaches the proposal in its fourth section.

**It has a long memory.** *Darkness Visible* calls itself "CNE's third look, since 2005, at the electricity sector." That continuity gives CNE standing to say what has and has not changed. Our history of PREPA's lost independence does some of this work, and the repo is the place to build it up.

## What we do better

**Every claim is traceable.** The op ed has 14 links, and nine of them go to primary documents: the Supreme Court opinion, two NEPR orders, the GAO report, EIA data, the Kwoka paper, the NEJM study, Tucker's book and New Fortress's own release. *Threading the Needle* names its sources in parentheses about three times. Its figures for legal fees ("surpassed $1.5 billion"), FEMA obligations ("approximately $13.5 billion") and the current rate ("approximately 27.5 cents") carry no source. There are no links in any of the three reports.

**Our numbers reproduce, or we say they don't.** Two figures in *Threading the Needle* do not follow from the brief's own inputs. By its own ratio of about 0.3 cents per $1 billion, a $9 billion to $12 billion recovery adds about 2.6 to 3.8 cents per kilowatt hour, not the "6.3 to more than 9 cents" it states. And the IEEFA estimate it cites, 1.6 cents over 35 years, comes to about $10.9 billion on the brief's own sales figure, not the "$5.1 billion" quoted next to it. CNE may be using declining sales, discounting or a different payment structure that the brief does not show, so the right word is unexplained, not wrong. The point is that a reader cannot check them. In *Darkness Visible* the gap is trivial: the losses in its Table 5 sum to about $3.728 billion against the $3.72 billion in the text.

**We label our own math.** Our outline marks every figure that is our arithmetic ("cálculos nuestros, no cifras de ninguna fuente") and every inference. CNE labels assumptions in passing, as in "for argument purposes," but does not separate sourced numbers from its own.

**We say what we don't know, by name.** Both of us hedge honestly. CNE writes that it is "not saying that such a failure will occur but rather that it cannot be ruled out." Our op ed has a whole section on what it does not yet know, including the constitutional problem with a statutory supermajority.

## What to take from CNE

1. Run the numbers on the trust: setup cost, yearly cost against a new private operator and a return to PREPA, financing, and the effect on an 800 kilowatt hour bill. This is the paused cost model, and every input and calculation will go in the ledger.
2. Add one benchmark table. A good candidate is grid operating cost per customer and outage minutes per customer (SAIDI) for Puerto Rico against a peer group of public and private utilities, from EIA Form 861 data, across several years.
3. Carry the contract analysis from the outline into the long report, section by section, the way *Connecting the Dots* does.
4. Open the long report with a one page summary of claim headers, each with its evidence.
5. Keep what we do better. The ledger is the reason a reader can trust our numbers more than CNE's, and that is worth more than any of the above.

## The audit ledger

The ledger is in `audit/claims.csv`, with instructions in `audit/README.md`. It now holds all 27 factual claims in the op ed. Fourteen are verified, nine are true but need a caveat or a better citation, and four are partly wrong and should be fixed before the op ed is republished:

- **The 2017 and 2018 "supermajority."** What the court enforced was the required vote of both public interest members of the board. A 2017 law removed that rule along with a four of five supermajority; the 2018 law restored only the public interest vote. The sentence should name the vote, not a supermajority.
- **New Fortress's "$6,500 million."** That is the debt owed to creditors in its U.K. restructuring plans. Group relief totals $9.6 billion. Say it took a plan for $6.5 billion in debt to court.
- **The empty consumer seat.** The election money was cut to about 20% of the request, not denied outright.
- **PREPA "born to be independent" in 1941.** The date is confirmed. That the 1941 law designed it to be independent is not, because nobody has read the original act.

The check runs on GitHub with every push. It fails if any number written in digits or any link in an audited document lacks a ledger row, and a stricter mode, meant as the bar for publishing, fails until every claim is verified. Numbers written as words, such as "cinco a cuatro," still need a row, but a person has to check them.
