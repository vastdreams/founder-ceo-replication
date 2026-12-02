# Sacked: Sex, Fraud, and the Fate of Firms That Fire Their Founder CEO

## Abstract

We follow the {{fr.founder_main.n_all}} founder CEOs fired for reasons other than fraud at S&P {{index_size}} firms in {{sample_start}}–{{sample_end}}. At the {{lh.bucket.stable.n}} large, long-listed firms, {{invest_usd}} invested the day after the news ends a median {{lh.stable.sp.m12.gap.median.shortfall_usd|absusd}} ahead of the same {{invest_usd}} in the S&P 500 after one year, {{lh.stable.sp.m24.gap.median.shortfall_usd|absusd}} ahead after two, {{lh.stable.sp.m36.gap.median.shortfall_usd|absusd}} ahead after three and {{lh.stable.sp.m60.gap.median.shortfall_usd}} behind after five. With so few firms the median is a weak test, but the mean gap rules out an average five-year loss larger than about {{lh.stable.sp.m60.gap.mean.ci_low.shortfall_usd}} per {{invest_usd}} invested. Smaller, younger founder firms fall far behind their industry, but do no worse than firms of similar size and book-to-market value. Buying after the news earns nothing unusual over one to five years. Across all fired CEOs, shares fall {{car.conduct.mm_m1p1.mean|abs}} in the three days around a firing over a personal scandal, about as after other firings, and {{car.criminal.mm_m1p1.mean|abs}} around a fraud firing; the {{car.sex_or_relationship.mm_m1p1.mean|abs}} fall after sex scandals rests on too few cases to judge.

## 1. Introduction

Large US firms run by their founders have been valued more highly than other firms [@villalonga2006], and those run by a founding family have been more profitable [@anderson2003]. Over {{lit_fahlenbrach_years}}, firms run by founders also earned higher returns than size, value and momentum would predict [@fahlenbrach2009]. One reading of this founder premium is that founders know things about their firms that no hired successor can learn quickly. If that reading is right, a firm whose board fires the founder should trail comparable firms for years, not days. If instead boards remove founders whose skills no longer fit the firm, the firm should do no worse than comparable firms once the founder has gone [@wasserman2003; @ewens2018]. This paper asks which of the two the record supports: what happens to a firm, and to an investor in it, over the one to five years after its board fires the founder.

A recent case makes the question concrete. In {{hook_month}}, after our sample ends, Nvidia's board accepted the resignation of its co-founder and chief executive, Jensen Huang, three days after opening an independent investigation, and twelve days later reinstated him [@nvidia2026form8k; @nvidia2026board; @nvidia2026reinstate]. The shares closed {{hook.nvda.day_ret|abs}} lower on the first trading day after the news [@cnbc2026nvidia]. A fall on the day says little about the years that follow, and those years are what this paper measures.

We take every founder dismissal at an S&P {{index_size}} firm in an open database of CEO departures [@gentry2021] that has share prices around the announcement. AI research assistants then check each case against filings and press reports under written rules (Section 3.2). Of the {{fa.n_kept}} founder dismissals that survive the check, the {{fr.founder_main.n_all}} for reasons other than fraud form the sample. We set each of these firms against four kinds of normal firm: the S&P 500, the average firm in its industry, its three closest competitors, and the firm closest to it in market value and in book-to-market value, which we call its size-and-value match. Book-to-market value is the value of a firm's equity in its accounts divided by its value on the stock market; a high ratio marks a firm the market prices cheaply. Every comparison starts at the close of the trading day after the announcement, when the news is public, and firms that are later delisted stay in it with the return their shareholders received.

Not every founder firm gives a fair test. The S&P {{index_size}} includes small firms whose fate can turn on a single product, contract or loan; the median founder firm outside the stable group defined below is worth {{lh.bucket.notstable.mv.median.bn}}. Such firms fail for many reasons, and their swings can hide, or imitate, the cost of losing a founder. The test that matters is at large firms with an established business, where a founder's departure is easiest to tell apart from the other reasons firms fail. We call a founder firm stable if, in the year before the dismissal, it was worth at least {{stable_mv_usd}} and had revenue of at least {{stable_rev_usd}}, and it had been listed for at least {{stable_years}} years. Of the founder firms, {{lh.bucket.stable.n}} meet all three conditions.

The answer for the stable firms is plain. For every {{invest_usd}} put in a stable founder firm the day after the announcement instead of the S&P 500, the median gap is {{lh.stable.sp.m12.gap.median.shortfall_usd|absusd}} ahead after one year, {{lh.stable.sp.m24.gap.median.shortfall_usd|absusd}} ahead after two, {{lh.stable.sp.m36.gap.median.shortfall_usd|absusd}} ahead after three and a shortfall of {{lh.stable.sp.m60.gap.median.shortfall_usd}} after five (Table 3 and Figure 1). Neither these gaps nor those to the other three benchmarks are reliable evidence that the stable firms did worse, or better, than normal firms. The evidence is thin because the firms are few and their fortunes differ widely: a test on the median would pick up, four times in five, only a gap larger than the whole amount invested (Table 1). The mean is measured more tightly. It rules out an average five-year loss to the S&P 500 larger than about {{lh.stable.sp.m60.gap.mean.ci_low.shortfall_usd}} per {{invest_usd}} invested (Section 5.1).

![Figure 1. Median return gap of founder firms to four benchmarks, one to five years after the founder is fired](/static/reports/founder-ceo/figures/fig7_founder_long_run.png)

*Figure 1. Median return gap of founder firms to four benchmarks, one to five years after the founder is fired.* Notes. Median buy-and-hold return of the founder firm minus the benchmark's, in percentage points, {{months_1y}}, {{months_2y}}, {{months_3y}} and {{months_5y}} months from the close of trading day {{d_ann1}} after the announcement: (a) stable founder firms, (b) the other founder firms. Hollow markers have p of {{alpha_level}} or more (Section 4.4); Table 3 gives the numbers and the five-year N, and Table IA.43 the N at three years.

The other {{lh.bucket.notstable.n}} founder firms, smaller and younger, do fall far behind their industry ({{lh.bucket.missing_fundamentals}} more lack the accounts to be placed in either group). Five years on, the median of their gaps to the average firm in their industry is a clear shortfall of {{lh.notstable.ind.m60.gap.median.shortfall_usd}} for every {{invest_usd}} invested. A gap can exceed the whole amount invested because it is the difference of two returns: a firm that loses most of its value while its industry more than doubles falls more than {{invest_usd}} behind. Against firms of their own size and book-to-market value, however, the same founder firms show no shortfall (Table 3). Their losses look like those of firms like them, not like a cost of losing the founder.

The firms' survival and accounts tell the same story. Within five years {{lh.stable.surv.m60.bankrupt}} of the stable founder firms go bankrupt, against {{lh.notstable.surv.m60.bankrupt}} of the others, and most stable firms that leave the stock market are taken over (Table 4). Within five years {{lh.stable.surv.m60.pr3.gone_firm}} of the stable firms that have three competitors are delisted, against {{lh.stable.surv.m60.pr3.gone}} of those competitors, but with so few firms that difference is too small to call real; the same holds for the other founder firms against their competitors and matches. Three years after the dismissal, the median stable firm's return on assets has changed by {{lh.stable.op.droa.pr3.y3.median|abs}} less than its competitors', a difference the data cannot separate from noise. The stable firms' revenue trails their competitors' in every year, but once the {{op_family}} operating tests are counted, that gap is not reliable evidence of a loss (Table 5).

For an investor who holds for one to five years, the news leaves nothing to earn. A portfolio that buys every stable founder firm the day after the announcement and holds each for five years earns {{lh.stable.cal.ff6.60m}} a month more than the standard market risks explain (Table 6), and no other group or holding period earns a return distinguishable from zero. Most of the fall in the shares comes before an investor can act on the news: over the six weeks up to the day after the announcement, the median stable founder firm trails the S&P 500 by {{lh.stable.pre.sp.median|abs}} and the median other founder firm by {{lh.notstable.pre.sp.median|abs}} (Table 2).

The title's other question is whether the reason for a firing matters when the news breaks. Here we use every CEO dismissal, founder or hired, whose announcement date is confirmed. Over the three trading days around the news, shares fall {{car.criminal.mm_m1p1.mean|abs}} when a CEO is fired for fraud or another legal violation. They fall {{car.conduct.mm_m1p1.mean|abs}} when the CEO is fired over a personal scandal, about as much as after other firings (Table 7). The {{car.sex_or_relationship.mm_m1p1.mean|n}} firings over sex or a relationship, which we call sex scandals, are followed by a fall of {{car.sex_or_relationship.mm_m1p1.mean|abs}}: too few cases, and too small a move, to tell from chance.

The paper contributes a record of every founder fired at an S&P {{index_size}} firm in the database that has share prices, checked case by case, with every source in the replication package. It follows those firms for five years against normal firms, split by size and stability, and so tests whether an established firm that fires its founder falls behind in its shares, its survival or its accounts. Section 2 sets out the three predictions the literature gives, Section 3 the sample and Section 4 the design and how to read its tests. Section 5 gives the long-run results, Section 6 what an investor could earn, Section 7 the weeks before the dismissal and Section 8 the announcement. Section 9 gives the checks and Section 10 the limits.

::: glance

### Table 1. Founder firms against normal firms over the five years after the founder is fired, S&P {{index_size}} founder dismissals, {{sample_start}} to {{sample_end}}

| What is measured | Stable founder firms | Other founder firms | All founder firms | Stable minus other, p |
|---|---|---|---|---|
| Panel A. Median gap to the S&P 500 by horizon, percentage points (p) |  |  |  |  |
| {{months_1y}} months | {{lh.stable.sp.m12.gap.median!num}} ({{lh.stable.sp.m12.gap.median!pv}}) | {{lh.notstable.sp.m12.gap.median!num}} ({{lh.notstable.sp.m12.gap.median!pv}}) | {{lh.all.sp.m12.gap.median!num}} ({{lh.all.sp.m12.gap.median!pv}}) | {{lh.diff.sp.m12.gap.median!pv}} |
| {{months_3y}} months | {{lh.stable.sp.m36.gap.median!num}} ({{lh.stable.sp.m36.gap.median!pv}}) | {{lh.notstable.sp.m36.gap.median!num}} ({{lh.notstable.sp.m36.gap.median!pv}}) | {{lh.all.sp.m36.gap.median!num}} ({{lh.all.sp.m36.gap.median!pv}}) | {{lh.diff.sp.m36.gap.median!pv}} |
| {{months_5y}} months | {{lh.stable.sp.m60.gap.median!num}} ({{lh.stable.sp.m60.gap.median!pv}}) | {{lh.notstable.sp.m60.gap.median!num}} ({{lh.notstable.sp.m60.gap.median!pv}}) | {{lh.all.sp.m60.gap.median!num}} ({{lh.all.sp.m60.gap.median!pv}}) | {{lh.diff.sp.m60.gap.median!pv}} |
| Panel B. Median five-year gap to the other benchmarks, percentage points (p) |  |  |  |  |
| Industry average | {{lh.stable.ind.m60.gap.median!num}} ({{lh.stable.ind.m60.gap.median!pv}}) | {{lh.notstable.ind.m60.gap.median!num}} ({{lh.notstable.ind.m60.gap.median!pv}}) | {{lh.all.ind.m60.gap.median!num}} ({{lh.all.ind.m60.gap.median!pv}}) | {{lh.diff.ind.m60.gap.median!pv}} |
| Industry's median firm | {{lh.stable.indmed.m60.gap.median!num}} ({{lh.stable.indmed.m60.gap.median!pv}}) | {{lh.notstable.indmed.m60.gap.median!num}} ({{lh.notstable.indmed.m60.gap.median!pv}}) | {{lh.all.indmed.m60.gap.median!num}} ({{lh.all.indmed.m60.gap.median!pv}}) | – |
| Size-and-value match | {{lh.stable.char.m60.gap.median!num}} ({{lh.stable.char.m60.gap.median!pv}}) | {{lh.notstable.char.m60.gap.median!num}} ({{lh.notstable.char.m60.gap.median!pv}}) | {{lh.all.char.m60.gap.median!num}} ({{lh.all.char.m60.gap.median!pv}}) | {{lh.diff.char.m60.gap.median!pv}} |
| Panel C. The five-year gap in more detail, against the S&P 500 unless stated |  |  |  |  |
| Shortfall per {{invest_usd}} invested, median | {{lh.stable.sp.m60.gap.median.shortfall_usd}} | {{lh.notstable.sp.m60.gap.median.shortfall_usd}} | {{lh.all.sp.m60.gap.median.shortfall_usd}} | – |
| Shortfall per {{invest_usd}} invested against the industry average, median | {{lh.stable.ind.m60.gap.median.shortfall_usd}} | {{lh.notstable.ind.m60.gap.median.shortfall_usd}} | {{lh.all.ind.m60.gap.median.shortfall_usd}} | – |
| Median gap, {{ci_pct}} bootstrap interval, percentage points | {{lh.stable.sp.m60.gap.median.ci_low!num}} to {{lh.stable.sp.m60.gap.median.ci_high!num}} | {{lh.notstable.sp.m60.gap.median.ci_low!num}} to {{lh.notstable.sp.m60.gap.median.ci_high!num}} | {{lh.all.sp.m60.gap.median.ci_low!num}} to {{lh.all.sp.m60.gap.median.ci_high!num}} | – |
| Smallest median gap the test picks up with {{power_pct}} power, percentage points | {{lh.stable.sp.m60.gap.median.mde_boot!num}} | {{lh.notstable.sp.m60.gap.median.mde_boot!num}} | {{lh.all.sp.m60.gap.median.mde_boot!num}} | – |
| Mean gap, {{ci_pct}} bootstrap interval, percentage points | {{lh.stable.sp.m60.gap.mean.ci_low!num}} to {{lh.stable.sp.m60.gap.mean.ci_high!num}} | – | – | – |
| Share of firms beating the S&P 500 (p) | {{lh.stable.sp.m60.beat_share}} ({{lh.stable.sp.m60.beat_share!pv}}) | {{lh.notstable.sp.m60.beat_share}} ({{lh.notstable.sp.m60.beat_share!pv}}) | {{lh.all.sp.m60.beat_share}} ({{lh.all.sp.m60.beat_share!pv}}) | – |
| Firms followed | {{lh.stable.sp.m60.gap.median!n}} | {{lh.notstable.sp.m60.gap.median!n}} | {{lh.all.sp.m60.gap.median!n}} | – |
| Panel D. Survival: share of firms delisted or bankrupt |  |  |  |  |
| Delisted within {{months_2y}} months | {{lh.stable.surv.m24.gone}} | {{lh.notstable.surv.m24.gone}} | {{lh.all.surv.m24.gone}} | {{lh.diff.surv.m24.gone!pv}} |
| Bankrupt within {{months_2y}} months | {{lh.stable.surv.m24.bankrupt}} | {{lh.notstable.surv.m24.bankrupt}} | {{lh.all.surv.m24.bankrupt}} | {{lh.diff.surv.m24.bankrupt!pv}} |
| Delisted within {{months_5y}} months | {{lh.stable.surv.m60.gone}} | {{lh.notstable.surv.m60.gone}} | {{lh.all.surv.m60.gone}} | {{lh.diff.surv.m60.gone!pv}} |
| Bankrupt within {{months_5y}} months | {{lh.stable.surv.m60.bankrupt}} | {{lh.notstable.surv.m60.bankrupt}} | {{lh.all.surv.m60.bankrupt}} | {{lh.diff.surv.m60.bankrupt!pv}} |
| Panel E. An investor after the news |  |  |  |  |
| Six-factor alpha a month, portfolio held months {{m_first}} to {{months_5y}} (p) | {{lh.stable.cal.ff6.60m}} ({{lh.stable.cal.ff6.60m!pv}}) | – | {{lh.all.cal.ff6.60m}} ({{lh.all.cal.ff6.60m!pv}}) | – |
| Panel F. Before and around the news |  |  |  |  |
| Return minus the S&P 500, trading days {{d_slide0}} to {{d_ann1}}, median (p) | {{lh.stable.pre.sp.median}} ({{lh.stable.pre.sp.median!pv}}) | {{lh.notstable.pre.sp.median}} ({{lh.notstable.pre.sp.median!pv}}) | {{lh.all.pre.sp.median}} ({{lh.all.pre.sp.median!pv}}) | – |

*Notes.* Section 3.3 defines stable and other founder firms. A dash marks a statistic not computed. Returns are buy-and-hold from the close of day {{d_ann1}}; delisted firms keep their delisting return. Gaps are taken firm by firm; per {{invest_usd}} invested, the stable firms' median interval runs from a {{lh.stable.sp.m60.gap.median.ci_low.shortfall_usd}} loss to a {{lh.stable.sp.m60.gap.median.ci_high.gain_usd}} gain. In brackets, p: Wilcoxon signed-rank, a binomial test of one half (share beating) or Newey-West (alpha). Last column: Mann-Whitney (returns) or Fisher exact (shares). Table 3 gives N by benchmark; for all founder firms the industry gaps rest on {{lh.all.ind.m60.gap.median|n}} firms and the size-and-value gap on {{lh.all.char.m60.gap.median|n}}. Holm-adjusted p of the all-founder industry-average gap: {{lh.all.ind.m60.gap.median.holm}} within its family of {{lh_family}} tests, {{lh.all.ind.m60.gap.median.holm32}} across all {{lh_family_all}}.

:::

## 2. What founders carry, and what the long run can show

Work on founders starts with whether they are worth more to their firms than hired managers. Among {{lit_villalonga_sample}}, firms whose founder was chief executive had the highest Tobin's q, and descendants who became chief executive lowered it [@villalonga2006]. Among {{lit_anderson_sample}}, firms with a founding family were more profitable than other firms, but only when a family member, founder or descendant, was chief executive [@anderson2003]. Founder-led firms also invested more in research and capital and earned higher returns than size, value and momentum predicted [@fahlenbrach2009]. Together these findings make up the founder premium on which the paper's question rests.

Later work asks whether the premium comes from the founder. Founders tend to leave after good performance rather than hang on after bad, which biases simple comparisons, although a positive effect survives instruments for founder status [@adams2009]. The share price response to a CEO's sudden death is on average the same for founders and others [@jenter2023]. In Danish firms, a chief executive's spell in hospital lowers profitability, while a spell for another senior manager does not, so the person at the top matters [@bennedsen2020]. In venture-backed startups, replacing a founder raises the chance of a successful exit once the decision to replace is instrumented [@ewens2018].

Other studies ask when founders lose the post and whether their hold on the firm lasts. Founders are often replaced as the firm reaches milestones that call for different skills [@wasserman2003], and founders who hold control can still be pushed out when the shares fall [@aran2024]. The value of founder control may also fade with time since the listing [@bebchuk2017], and firm value falls as insiders' voting rights rise relative to their cash-flow rights [@gompers2010]. Yet turnover at dual-class firms is as sensitive to performance as elsewhere [@aran2025]. In Poland, poorly performing founders are less likely to be dismissed than other chief executives [@kowalewski2019].

A second line of work asks when boards act and what follows. Boards dismiss chief executives after poor performance, including poor performance of the industry [@jenter2015], and share prices lag the market in the year before the chief executive leaves [@weisbach1988]. Among {{lit_morck_sample}}, boards replace managers whose firms trail their industry, hostile takeovers concentrate in declining industries, and firms run by a member of the founding family face fewer of either [@morck1989]. Operating performance worsens before a change of chief executive and improves after it [@huson2004]. A dismissal after an industry downturn can be an efficient rematch rather than a mistake [@eisfeldt2013], and large pay cuts appear to serve as a substitute for one [@gao2012]. Other work looks at how often boards act and whom they choose next. Dismissals are rare, which suggests boards treat a change as costly [@taylor2010]. Turnover has nonetheless become more frequent over time [@kaplan2012]. Most new chief executives are insiders or people the board already knows [@cziraki2022].

A further strand asks how the market and the firm respond once the board acts. Volatility rises more after forced than after voluntary exits [@clayton2005], and the market's reaction depends on the dismissed chief executive's record: in Swiss firms, shares rise when the board fires a chief executive whose firm had underperformed and fall when it fires one whose firm had outperformed [@kind2011]. The reaction is more negative when the board appears to have judged the chief executive against the directors' other firms [@chen2026]. How turnover events are classified and performance is measured can change the results a great deal; once those choices are checked, the evidence that industry returns predict CEO turnover is weak and fragile [@fee2018].

A last line of work concerns how to measure returns over years. Long-run abnormal returns are hard to measure. Tests against reference portfolios are biased, while a single control firm of similar size and book-to-market value gives well-specified tests [@barber1997]. With carefully built reference portfolios, a bootstrapped skewness-adjusted t gives well-specified tests in random samples, as do calendar-time portfolios, though both can fail in non-random samples [@lyon1999]; and calendar-time portfolios also allow for returns that move together across firms [@mitchell2000]. Firms that have just issued shares lag firms of the same size for years [@loughran1995], so a benchmark that ignores how recently a firm listed or raised equity can manufacture a long-run shortfall. Delisted firms must keep their delisting returns [@shumway1997].

These strands give three predictions, each of which the data can test. The first is founder knowledge: if founders carry knowledge that outsiders lack, a firm whose board fires the founder trails normal firms for years afterwards, and the shortfall is clearest at stable firms, where fewer other things can sink a firm. The second is fit: if boards fire founders whose skills no longer fit the firm, the firm does no worse than comparable firms after the founder has gone. The third is prices: if the market prices the news once it is public, an investor who buys or sells after the announcement earns nothing unusual. None of the studies above follows the firms whose board fired the founder for five years against the market, the industry, the closest competitors and the size-and-value match; this paper tests all three predictions on the same firms against the same benchmarks.

## 3. Data and sample

### 3.1 Dismissals

The departures come from the open CEO dismissal database of @gentry2021. The article covers {{lit_gentry_start}} to {{lit_gentry_end}}; the public release we use extends it to {{db_start}} to {{sample_end}} [@gentry2024data]. It codes the reason for every CEO departure at S&P {{index_size}} firms from press coverage and filings, and an independent coder who recoded a sample of its events agreed with the original codes {{lit_gentry_agreement_pct}}% of the time [@gentry2021]. The sample starts in {{sample_start}} because daily prices that include later-delisted firms start then. The database's codes {{db_code_dismiss_a}} (dismissal for job performance) and {{db_code_dismiss_b}} (dismissal for legal violations or personal conduct) count as dismissals. Because press releases rarely say that a CEO was dismissed [@gow2017], we count, like the database, a resignation under board pressure as a dismissal, including one during an investigation, a scandal or an activist campaign.

We set aside dismissals whose main reason is fraud or another legal violation: financial misconduct, a legal or regulatory breach by the firm, or criminal charges against the CEO. In those cases the firm itself is in trouble with the law, so these dismissals serve only as a comparison group. Each departure is linked to the firm's identifier at the Securities and Exchange Commission, and through it to daily prices from Sharadar's Core US Equities data, which include firms later delisted. Table IA.3 traces the dismissals from the database to the samples.

### 3.2 Founders and the case checks

A CEO is a founder if he or she founded or co-founded the firm or its direct predecessor; heirs and long-serving CEOs who joined later are not. Reading every source for some {{a.n_lr_forced}} dismissals by hand is not feasible, so AI does the reading, in four steps. The first step is the model coding: a language model reads the database's notes and sources, the 8-K, cited press releases, the CEO's Wikipedia article and New York Times articles, and codes whether the CEO founded the firm, whether the exit was forced and why the board acted, each with a supporting quote. The second step is the first review: an AI research assistant checks the model's founder codes on dismissals, and its fraud and personal-conduct codes, against the sources, and keeps {{code.founder.share_kept}} of the founder codes it checks (Table IA.3). We call the codes the first review leaves the first coding.

The third step is the case checks: AI research assistants go through every founder departure case by case, under written rules applied to every case (Internet Appendix A). They removed {{fa.n_planned_dropped}} planned successions that the database records as dismissals, moved dates to the first public report and recoded four reasons, and they added {{fa.n_forced_resign_added}} founders whom the database codes as retiring but who were forced to resign. That leaves {{fa.n_kept}} founder dismissals, of which {{fr.founder_main.n_all}} are for reasons other than fraud and form the main sample. For {{lh.bucket.pushed.n}} of the {{fr.founder_main.n_all}}, the sources state that the board pushed the founder out. For the rest, the sources record a departure that the database codes as a dismissal but state no pressure. The {{lh.bucket.pushed.n}} clearly pushed out show no five-year gap that can be told from chance either (Section 9).

The fourth step is the second coding, which tests the first coding. Three separate AI models, none given the first coding, the paper's results or one another's codes, recoded a random fifth of the cases the first review checked: {{sc_n_founder}} founder codes and {{sc_n_reason}} reason codes (Internet Appendix L). We report the share of cases on which two codings agree and Cohen's kappa, which discounts the agreement that chance alone would give (a kappa of one is perfect agreement, zero no better than chance).

On whether the CEO founded the firm, the second coders agree with the first coding in {{sc_founder_agree_lo}} to {{sc_founder_agree_hi}} of cases, close to the {{lit_gentry_agreement_pct}}% at which the database's own recoding agreed. Their kappas, {{sc_founder_kappa_lo}} to {{sc_founder_kappa_hi}}, are the weakest of the three questions, and the intervals around them are wide, with lower ends from {{sc_founder_ci_lo}} to {{sc_founder_ci_lo_max}}. For the reader this means the founder codes are right in most cases but not all: the second coders' majority differs from the first coding on {{sc_founder_maj_differ}} of the {{sc_founder_maj_n}} founder codes, {{sc_founder_to_yes}} toward founder and {{sc_founder_to_not}} away from it. We have not re-estimated the results with those codes changed.

On the board's main reason, one of {{reason_codes}} codes, the second coders agree with the first coding in {{sc_reason_agree_lo}} to {{sc_reason_agree_hi}} of cases (kappa {{sc_reason_kappa_lo}} to {{sc_reason_kappa_hi}}). On the split that defines the main sample, fraud or another legal violation against any other reason, they agree in {{sc_split_agree_lo}} to {{sc_split_agree_hi}} of cases (kappa {{sc_split_kappa_lo}} to {{sc_split_kappa_hi}}). The split into the founders the board pushed out and the rest has not been second-coded. No human coder has checked any of the codes, and the second coders are AI models like the assistants that made the first coding, so their errors need not be independent of its errors. All four codings of every case are in the replication package, with the case files that quote every source, for independent verification.

### 3.3 Stable firms

The stable rule picks out firms whose business does not turn on one product, one customer or one round of financing, because there a founder's departure is easier to tell apart from the other reasons a firm fails. It uses three markers, all measured before the announcement. Size is the market value at the fiscal year-end before the dismissal, in {{dollar_year}} dollars. Revenue in that year marks an operating business with real sales. Years listed count from the firm's first share price. The price file starts on {{price_file_start}}, so a firm priced from that day is treated as meeting the listing rule, although its true first listing is earlier and not recorded. Of the {{lh.bucket.stable.n}} stable firms, {{lh.strict.by_assumption.n}} pass the five-year rule only this way, and Section 9 drops them. A fourth marker, membership of the S&P 500 on the announcement date, gives a variant; the other firms in the database are in the {{sp_midcap}} or {{sp_smallcap}}.

A stable firm has a market value of at least {{stable_mv_usd}}, revenue of at least {{stable_rev_usd}} and at least {{stable_years}} years of listing. The floor sits well above {{operator_floor_usd}}, since a firm of that size is tiny even inside the S&P {{index_size}}, and low enough to keep firms of the {{sp_midcap}}. Two variants were fixed at the same time and are reported beside the main rule. One is a loose rule ({{loose_mv_usd}}, {{loose_rev_usd}} and {{loose_years}} years); the other is membership of the S&P 500.

Table 2 describes the groups. Of the {{fr.founder_main.n_all}} founder firms, {{lh.bucket.stable.n}} meet the stable rule. Their median market value is {{lh.bucket.stable.mv.median.bn}} and their median revenue {{lh.bucket.stable.rev.median.bn}}. The other founder firms have a median market value of {{lh.bucket.notstable.mv.median.bn}} and have been listed for a median {{lh.bucket.notstable.years_listed.median}} years. Only {{lh.bucket.sp500.n}} founder firms were in the S&P 500 when the board acted. Results are reported for each group and for the two size tiers on either side of {{stable_mv_usd}}. The {{lh.bucket.missing_fundamentals}} founder firms without annual statements belong to no stability group.

We fixed and recorded the stable rule and its variants, the groups, the horizons, the four benchmarks and the families of long-run return tests before computing any long-run result for the stable or other founder firms. Gaps for all founder firms together at one, three and five years against the S&P 500, the industry average and the competitors had been computed earlier; Internet Appendix K lists the checks added later.

<!-- TABLE:2 -->

## 4. Design

### 4.1 Returns from the day after the news

The investor in this paper buys at the close of trading day {{d_ann1}} after the announcement, when the news has been public for at least a full trading day. From there we measure buy-and-hold returns over {{months_1y}}, {{months_2y}}, {{months_3y}} and {{months_5y}} months of {{trading_days_per_month}} trading days, and subtract the buy-and-hold return of a benchmark:

$$BHAR_i(h) = \prod_{t=2}^{T_h}(1+R_{it}) - \prod_{t=2}^{T_h}(1+R_{bt}). \tag{1}$$

Here $R_{it}$ is the firm's daily total return, $R_{bt}$ the benchmark's, and $T_h$ the last trading day of horizon $h$. The gap is in percentage points of the amount invested. Because it is the difference of two returns, it can exceed the whole amount invested when the firm loses most of its value while the benchmark more than doubles. Firms dismissed in the last years of the sample have not yet reached the longer horizons.

The market is the S&P 500 total return, measured by the SPDR S&P 500 exchange-traded fund with dividends reinvested. The industry average is the mean buy-and-hold return of the other firms in the founder firm's Fama-French industry (one of {{ff_industries}}) over the same window, not rebalanced. The pool holds only firms that appear at any time in the database of CEO departures, which covers S&P {{index_size}} firms, and that filed accounts for the fiscal year before the dismissal, so firms later delisted stay in it. The industry's median firm, a check on the average, takes the median of the same returns.

The three closest competitors are chosen in steps. Candidates share the firm's 4-digit industry code; if there are none, its 3-digit code; if still none, its Sharadar industry. Each candidate is within {{size_band}} of the firm's market value and had no recorded CEO change in the three years before. The three with the nearest return over the prior year are averaged. The size-and-value match is the standard long-run benchmark of @barber1997. It is the firm within {{char_band}} of the founder firm's market value with the nearest ratio of book equity to market value, drawn from every US listed firm in the price data with positive book equity and no recorded CEO change in the three years before; a founder firm with no candidate in the band has no match. The competitors are also matched on the firm's decline before the dismissal. That decline may itself predict later returns, so the competitors check the size-and-value match rather than replace it. A fifth benchmark, a firm in the same industry and size band with the nearest profitability, is reported in the appendix.

We read medians, because a few founder firms multiplied in value and pull the means far from the typical firm. Medians are tested with the Wilcoxon signed-rank test. Against the S&P 500 and the industry average, five-year medians of a single firm's gap lean negative even without an event, because long-horizon returns are skewed [@barber1997]; the size-and-value match is the well-specified benchmark, and the paper reads the other two with that in mind. Means are tested with the skewness-adjusted t of @lyon1999 and a bootstrap interval of {{boot_draws}} draws, and the share of firms beating each benchmark with a binomial test.

### 4.2 Delisting and survival

A firm that is delisted stays in the sample. On its last day it takes a delisting return of zero for a takeover and minus {{delist_bankrupt}} for a bankruptcy or liquidation. Any other delisting gets minus {{delist_other}}, close to the average loss on NYSE and AMEX delistings for poor performance [@shumway1997]. The proceeds are then held in the market to the end of the horizon. The same rule applies to every benchmark firm, so the comparison carries no survivorship bias. Survival is the share of firms whose stock leaves the market within each horizon, by how it left, set against the same share among the firm's competitors and its match.

### 4.3 Profitability, revenue and the investor's portfolio

Operating performance comes from as-reported annual statements. For fiscal years {{fy_list}} after the year of the announcement, we take the change in return on assets since the year before the dismissal. We take the growth of revenue over the same span, and set each against the competitors and the match. Tests of operating performance are well specified only when benchmark firms had similar operating performance, such as return on assets, before the event [@barber1996]. The competitors are matched on the prior year's stock return rather than on profitability, so they approximate that standard; the profitability match in the appendix follows it more closely. Only firms still filing enter, so Table 4 counts those that left.

The investor's test is a calendar-time portfolio. Each month it holds, equally weighted, every founder firm bought at the close of day {{d_ann1}} within the holding period, from one to five years. Its monthly return over the risk-free rate is regressed on the five factors of @famafrench2015 and momentum; the intercept, the alpha, is the return those risks do not explain. A second portfolio holds each founder firm less its three closest competitors.

### 4.4 How to read the tests

Every comparison in the paper comes with a p-value: the probability of a gap at least as large as the one observed if only chance were at work. A small p means chance rarely produces such a gap. We say a gap can be told from chance, or is reliable evidence of a difference, when p is below {{alpha_level}}, and otherwise that chance could produce it. A large p does not mean that there is no effect: with few firms whose returns differ widely, a test can miss a real gap. For the main comparisons we therefore also give a {{ci_pct}} interval, the range of gaps the data are consistent with, and the smallest gap the test would pick up four times in five.

When several tests answer one question, the chance that one of them gives a small p by luck grows with the number of tests. The Holm adjustment raises each p to allow for this. The long-run tests were grouped in advance into families. For each of two groups, the stable firms and all founder firms, four horizons and four benchmarks give a family of {{lh_family}} tests of buy-and-hold returns, {{lh_family_all}} in all; the calendar-time alphas form a family of {{lh_family}}. We report each result with its own p. Within each family of {{lh_family}}, the Holm adjustment leaves every stable-firm test at {{lh.stable.sp.m60.gap.median.holm}} and one all-founder test below {{alpha_level}} (Section 5.2). Results for the other groups carry p-values before adjustment.

## 5. The long run after a founder is fired

### 5.1 Stable firms

At stable founder firms, no gap to any benchmark at any horizon from one to five years can be told from chance (Table 3 and Figure 1). Against the S&P 500 the median stable firm is {{lh.stable.sp.m12.gap.median}} ahead one year after the news (p {{lh.stable.sp.m12.gap.median|p}}) and {{lh.stable.sp.m60.gap.median|abs}} behind five years after it (p {{lh.stable.sp.m60.gap.median|p}}).

<!-- TABLE:3 -->

The other benchmarks agree. For every {{invest_usd}} invested, the median stable firm ends five years {{lh.stable.pr3.m60.gap.median.shortfall_usd}} behind its three closest competitors, on the {{lh.stable.pr3.m60.gap.median|n}} stable firms that have three, and {{lh.stable.char.m60.gap.median.shortfall_usd}} behind its size-and-value match. The widest gap is to the industry average, {{lh.stable.ind.m60.gap.median.shortfall_usd}}. None of these gaps can be told from chance (Table 3 gives the p-values).

These estimates are imprecise, and the reason lies in the firms. Their fortunes after the founder left range from Chipotle Mexican Grill and PSS World Medical, which more than doubled, to Calpine, which went bankrupt, and Chesapeake Energy, which lost most of its value (Table IA.42). With {{lh.stable.sp.m60.gap.median|n}} firms spread this widely, the median test would detect a five-year gap to the S&P 500 only if it were about {{lh.stable.sp.m60.gap.median.mde_boot}} or more ({{power_pct}} power; Table 1), more than the whole amount invested. A smaller median loss could go unseen, which is why we say that a gap cannot be told from chance, not that there is none.

The mean is measured more tightly. Its {{ci_pct}} bootstrap interval runs from {{lh.stable.sp.m60.gap.mean.ci_low|num}} to {{lh.stable.sp.m60.gap.mean.ci_high}}, which rules out an average five-year loss to the S&P 500 larger than {{lh.stable.sp.m60.gap.mean.ci_low.shortfall_usd}} per {{invest_usd}} invested.

The median gap is the median of each firm's own gap to the index, each over that firm's own five years. It is therefore not the difference between what {{invest_usd}} became in the median firm and in the median index holding, which come from different firms and dates (Internet Appendix K).

### 5.2 By size and index

The other founder firms fall far behind the broad benchmarks. For every {{invest_usd}} invested, the median one ends five years {{lh.notstable.sp.m60.gap.median.shortfall_usd}} behind the S&P 500 (p {{lh.notstable.sp.m60.gap.median|p}}) and {{lh.notstable.ind.m60.gap.median.shortfall_usd}} behind its industry average (p {{lh.notstable.ind.m60.gap.median|p}}), both p-values before any allowance for the number of tests (Table 1).

Against the firms most like them, the same founder firms have no shortfall that can be told from chance. The median other founder firm ends five years {{lh.notstable.char.m60.gap.median}} ahead of its size-and-value match. Against its three closest competitors, on fewer firms, it ends {{lh.notstable.pr3.m60.gap.median|abs}} behind, a gap chance could produce (Table 3).

Set the two groups side by side and the source of the stable firms' lead is plain. Against the S&P 500 and the industry, stable firms do better than the other founder firms at every horizon. Against the size-and-value match they do worse at every horizon. So the stable firms lead only against the broad benchmarks: measured against firms of their own size and book-to-market value, the smaller founder firms do no worse. Of the {{lh_family}} differences between the groups, over four horizons and four benchmarks, only one is larger than chance easily produces: against the industry average at five years (Mann-Whitney p {{lh.diff.ind.m60.gap.median|p}}, before adjustment; Table 3, Panel C).

Splitting by size alone gives the same picture against the industry average. Over five years the median founder firm worth less than {{stable_mv_usd}} trails its industry by {{lh.lt1bn.ind.m60.gap.median|abs}} (p {{lh.lt1bn.ind.m60.gap.median|p}}), and the median firm worth more trails by {{lh.ge1bn.ind.m60.gap.median|abs}}, a gap chance could produce (Table IA.43). The founder firms in the S&P 500 are too few for most comparisons. Over five years they trail the index itself by a median {{lh.sp500.sp.m60.gap.median|abs}}, a gap chance could also produce.

Taking all founder firms together, one test stands out. Their median five-year shortfall against the industry average, {{lh.all.ind.m60.gap.median|abs}}, is the only one of the {{lh_family}} median gaps tested on all founder firms that survives the Holm adjustment (Holm p {{lh.all.ind.m60.gap.median.holm}}; Table 1). Across all {{lh_family_all}} tests, on stable and all founder firms together, it does not (Holm p {{lh.all.ind.m60.gap.median.holm32}}). Nor does it have a counterpart that can be told from chance against the industry's median firm or the size-and-value match (Table 1). This industry gap therefore cannot be told apart from what firms of this size and book-to-market value usually do.

### 5.3 Survival

Stable founder firms rarely go bankrupt (Table 4). Within five years {{lh.stable.surv.m60.gone}} of them have left the stock market, {{lh.stable.surv.m60.takeover}} through a takeover and {{lh.stable.surv.m60.bankrupt}} in bankruptcy. Their competitors leave less often and their matches about as often, but neither difference can be told from chance. Of the stable firms that have three competitors, {{lh.stable.surv.m60.pr3.gone_firm}} are delisted within five years, against {{lh.stable.surv.m60.pr3.gone}} of their competitors, and {{lh.stable.surv.m60.char.gone}} of the size-and-value matches are delisted (Table 4).

The other founder firms leave the market more often than the stable ones in the first two years. Within two years {{lh.notstable.surv.m24.gone}} of them are delisted, against {{lh.stable.surv.m24.gone}} of the stable firms, and {{lh.notstable.surv.m24.bankrupt}} are bankrupt, against none of the stable firms. Both gaps are larger than chance easily produces (Fisher exact tests, before adjustment; Table 1). Within five years {{lh.notstable.surv.m60.gone}} of the other founder firms have left the market and {{lh.notstable.surv.m60.bankrupt}} have gone bankrupt, and by then chance could produce the gaps to the stable firms.

Yet firms like them leave at rates that cannot be told apart from theirs. Within five years the other founder firms' own competitors leave at a rate of {{lh.notstable.surv.m60.pr3.gone}} and their matches at {{lh.notstable.surv.m60.char.gone}} (Table 4). Neither rate differs from the founder firms' by more than chance allows, so the founder firms' higher delisting rate cannot be told apart from what similar firms usually do.

<!-- TABLE:4 -->

### 5.4 Profitability and revenue

Profitability does not move against the benchmarks by more than chance allows (Table 5). By fiscal year {{fy_post3}}, the median stable founder firm's return on assets has changed by {{lh.stable.op.droa.firm.y3.median}} since the year before the dismissal. Set against the change at its competitors, the change is {{lh.stable.op.droa.pr3.y3.median}} (p {{lh.stable.op.droa.pr3.y3.median|p}}). For all founder firms, the change against the competitors is {{lh.all.op.droa.pr3.y3.median}} (p {{lh.all.op.droa.pr3.y3.median|p}}).

Revenue at stable firms trails their competitors' in every year examined. In the second fiscal year after the announcement, the median stable founder firm's revenue ends {{lh.stable.op.grev.pr3.y2.median.rel|abs}} below the level its competitors' growth since the year before the dismissal would imply ({{lh.stable.op.grev.pr3.y2.median.rel|n}} firms, p {{lh.stable.op.grev.pr3.y2.median.rel|p}} before adjustment). In the third and fifth years the shortfall is {{lh.stable.op.grev.pr3.y3.median.rel|abs}} and {{lh.stable.op.grev.pr3.y5.median.rel|abs}}. Against the size-and-value match it is smaller: the stable firms' revenue ends the second fiscal year {{lh.stable.op.grev.char.y2.median.rel|abs}} short, a gap chance could produce (Table 5).

Once the number of tests is allowed for, none of these gaps can be told from chance. Across the {{op_family}} operating tests on stable firms, two measures against two benchmarks in four years, the smallest Holm-adjusted p is {{lh.stable.op.grev.pr3.y2.median.holm_op}} (Table 5). For all founder firms we use a different measure, the change in the growth rate of revenue, which nets out the faster growth they had before the dismissal. By that measure their revenue growth slows by {{fg.founder.ind.rev.y3.median|abs}} a year more than at the industry's median firm (p {{fg.founder.ind.rev.y3.median|p}} before adjustment). Against the single closest competitor the slowdown cannot be told from chance (Internet Appendix H). The closest competitors are chosen on a similar share price record, not on growth, and acquisitions by either side would move the comparison.

<!-- TABLE:5 -->

## 6. What an investor can earn after the news

An investor who learns of the dismissal can buy the founder firm, or sell it short, from the close of the next trading day. Table 6 reports what each strategy would have earned over one to five years, and none earns a return that can be told from zero. The return is measured as an alpha: what a portfolio earns each month beyond what its exposure to six standard risks (the market, size, value, profitability, investment and momentum) explains. Held for five years, a portfolio of all founder firms earns an alpha of {{lh.all.cal.ff6.60m}} a month (p {{lh.all.cal.ff6.60m|p}}), and a portfolio of stable founder firms {{lh.stable.cal.ff6.60m}} (p {{lh.stable.cal.ff6.60m|p}}).

<!-- TABLE:6 -->

Against their own competitors the founder firms do no better. Held for five years, a portfolio that holds the founder firms and sells their competitors earns {{lh.all.cal.spread.60m}} a month (p {{lh.all.cal.spread.60m|p}}). The highest alpha in the table, {{lh.all.cal.ff6.12m}} a month for all founder firms held a year, is one that chance often produces even on its own (p {{lh.all.cal.ff6.12m|p}}).

These portfolios are thin, so the test is weak. The five-year portfolio of stable founder firms holds {{lh.stable.cal.ff6.60m.firms}} firms in an average month. The test would pick up an alpha four times in five only if it were about {{lh.stable.cal.ff6.60m.mde}} a month, or {{lh.stable.cal.ff6.60m.mde_annual}} a year compounded; a smaller one could be missed.

## 7. Before the dismissal

Founder firms' shares were already falling before the news. Over the six weeks to the day after the announcement, they trail the S&P 500 by {{fv.founder.sp.slideann.ret.mean|abs}} on average, their industry by {{fv.founder.ind.slideann.ret.mean|abs}} and their three closest competitors by {{fv.founder.pr3.slideann.ret.mean|abs}} (Table IA.44). Most of the gap opens before the news. Over the three announcement days alone, the founder firms dated to the day lose {{fv.founder.pr3.ann.ret.mean|abs}} against their competitors, too little to tell from chance (p {{fv.founder.pr3.ann.ret.mean|p}}).

Both groups had fallen. Over the same six weeks the median stable founder firm trails the S&P 500 by {{lh.stable.pre.sp.median|abs}} (p {{lh.stable.pre.sp.median|p}}), and the median other founder firm by {{lh.notstable.pre.sp.median|abs}} (p {{lh.notstable.pre.sp.median|p}}; Table 2). Over the year before those six weeks, the median founder firm trails the index by {{lh.all.pre.prior.median|abs}}, and the median stable firm by {{lh.stable.pre.prior.median|abs}} (Table 2). Earlier work finds that boards dismiss chief executives after poor performance [@jenter2015]. This paper does not test that mechanism; the gaps here describe the firms rather than explain the dismissal.

Dismissals in general follow the same pattern (Figure IA.6). Over trading days {{d_slide0}} to {{d_slide1}}, the run-up to the announcement, firms whose board dismisses the CEO lag the whole US market by {{drift.forced.pre_m30m2.mean|abs}}, while firms whose CEO retires move with it. In the three months after the news, the mean return of neither group can be told from the market's, although the median dismissing firm trails the S&P 500 over six months (Internet Appendix J).

## 8. The announcement: personal scandal and fraud

At the announcement, fraud dismissals carry a larger fall than scandal dismissals. These tests cover every CEO dismissal, founder or hired, whose announcement date comes from the database or from a check of filings and press; we call these dismissals well-dated. Of the {{a.n_forced}} well-dated dismissals, the {{car.forced.mm_m1p1.mean|n}} with a share price on every day of the three-day window enter the tests.

<!-- TABLE:7 -->

Both kinds of news have been studied before. Earlier work finds that personal indiscretions by executives lower the share price when they become public [@cline2018; @larcker2016]. Shares also fall when a chief executive is accused of sexual misconduct [@mooibroek2021], and when sexual harassment at a firm becomes public [@abeysekera2024; @borellikjaer2021]. After #MeToo, directors also resigned more often from firms that had reported more leadership changes before it [@baharad2026]. The second body of evidence concerns fraud. Managers who misreport usually lose their jobs [@karpoff2008jfe], and firms caught misreporting lose far more than their legal penalties [@karpoff2008jfqa]. Boards are more likely to dismiss those who manage earnings, before outside penalties arrive [@hazarika2012], and after financial misconduct they force out the chief executive more often where employees and directors are prosocial [@bereskin2020].

Over the three trading days around the news, shares fall {{car.conduct.mm_m1p1.mean|abs}} after a dismissal over a personal scandal and {{car.criminal.mm_m1p1.mean|abs}} after one over fraud or another legal violation (Table 7). The difference of {{cardiff.conduct_vs_criminal.mm_m1p1.diff_mean}} is larger than chance easily produces (p {{cardiff.conduct_vs_criminal.mm_m1p1.diff_mean|p}}). It is not the cost of losing the CEO alone: a fraud is often disclosed with the dismissal, and its news cannot be separated from the news that the CEO is gone.

A scandal dismissal looks like any other dismissal not over fraud. After those other dismissals shares fall {{car.performance.mm_m1p1.mean|abs}}, slightly less than after a scandal, a difference that chance easily produces (p {{cardiff.conduct_vs_performance.mm_m1p1.diff_mean|p}}). The comparison could detect only differences larger than about {{equiv.scandal_gap.mm_m1p1.mde}}. Dismissals over sex or a relationship, which we call sex scandals, number only {{car.sex_or_relationship.mm_m1p1.mean|n}}, and their average return of {{car.sex_or_relationship.mm_m1p1.mean}} is too small to tell from chance (p {{car.sex_or_relationship.mm_m1p1.mean|p}}; Table 7).

Scandals in which the board kept its chief executive are the natural comparison. Around the first press report, shares fell {{scandal.departed.first_report.car_m1p1.mean|abs}} where the chief executive later left and {{scandal.kept.first_report.car_m1p1.mean|abs}} where the board kept the chief executive. Of the {{scandal.n_events}} scandals found in the New York Times, the board kept its chief executive in {{scandal.n_kept}}, too few to tell the two groups apart (Internet Appendix E). Founders dismissed over a personal scandal number only {{fr.founder_scandal.n_all}}, too few to average; Internet Appendix D names them.

## 9. Robustness

Does the result depend on where the stable line is drawn? It does not: under no cut-off does the stable firms' five-year gap to the S&P 500 or to the size-and-value match become one that can be told from chance (Table IA.43). The main rule gives the smallest gap to the S&P 500, {{lh.stable.sp.m60.gap.median}}. The variants give larger shortfalls: {{lh.sp500.sp.m60.gap.median|num}} for the founder firms in the S&P 500, {{lh.loose.sp.m60.gap.median|num}} under the loose rule and {{lh.ge1bn.sp.m60.gap.median|num}} for all founder firms worth {{stable_mv_usd}} or more. The loose rule lowers each threshold, the size tiers split at the same market value without the revenue and listing conditions, and S&P 500 membership replaces all three.

The loose rule admits {{lh.bucket.loose.n}} founder firms. Against the size-and-value match their five-year gap is {{lh.loose.char.m60.gap.median}} (p {{lh.loose.char.m60.gap.median|p}}). Against the industry average it is {{lh.loose.ind.m60.gap.median}} (p {{lh.loose.ind.m60.gap.median|p}} before adjustment; Table IA.43).

Dropping doubtful firms does not change the stable result: no check finds a five-year gap that can be told from chance. The first check drops the {{lh.strict.by_assumption.n}} stable firms that meet the listing rule only because the price file starts when it does. That leaves {{lh.bucket.strict.n}}, of which {{lh.strict.sp.m60.gap.median|n}} have five years of returns. Over five years they trail the S&P 500 by a median {{lh.strict.sp.m60.gap.median|abs}} (p {{lh.strict.sp.m60.gap.median|p}}; the same firm sits at the median here, among all founder firms worth {{stable_mv_usd}} or more and among all founder firms), a wider gap than the full group's. Against no benchmark is a gap at three or five years one that can be told from chance (Table IA.43).

The second check keeps only the stable founder firms whose dismissal is dated to the day. Over five years they trail the S&P 500 by a median {{lh.stable.wd.sp.m60.gap.median|abs}} (Table IA.41), more than the full stable group, but like it by a gap chance could produce. The same two firms sit at the middle of this group and of the check without the dot-com years below, so the two medians coincide.

The third check keeps only the {{lh.bucket.pushed.n}} founders, stable or not, whom the case check found clearly forced out. Over five years they trail the S&P 500 by a median {{lh.pushed.sp.m60.gap.median|abs}} and end {{lh.pushed.char.m60.gap.median}} ahead of their size-and-value match. Against the industry average, the one gap that survives the Holm adjustment on all founder firms in Table 1, they trail by {{lh.pushed.ind.m60.gap.median|abs}} (p {{lh.pushed.ind.m60.gap.median|p}}; Table IA.43), the same firm's gap as at the median of founder firms worth {{stable_mv_usd}} or more in Section 5.2.

The benchmarks themselves can be checked (Table IA.45). The first benchmark check leaves out the founder firms dismissed in {{close_cohort_a}}, whose five years run through the bursting of the dot-com bubble. The stable firms that remain still show no gap that can be told from chance: over five years they trail the S&P 500 by a median {{lh.close.ex9902.stable.sp.m60.median|abs}}. Outside the stable group, the shortfalls shrink once those years are left out, and chance could produce them. The other founder firms' median five-year gap is {{lh.close.ex9902.notstable.ind.m60.median}} to the industry average and {{lh.close.ex9902.notstable.sp.m60.median|num}} to the S&P 500. For all founder firms the gap to the industry average is {{lh.close.ex9902.all.ind.m60.median|num}} (p {{lh.close.ex9902.all.ind.m60.median|p}}).

Leaving out the {{lh.close.ex0709.all.dropped}} dismissals of {{close_cohort_b}} instead widens the all-founder gap to the industry average, to {{lh.close.ex0709.all.ind.m60.median}}, which still survives the Holm adjustment.

The second benchmark check rebuilds the industry pool without the firms that first appear in the database of CEO departures after the dismissal, a median {{lh.close.pool.later_share.median_m60}} of each pool. Against that pool the all-founder five-year gap to the industry average is {{lh.close.pit.all.indpit.m60.median}}, with a Holm p of {{lh.close.pit.all.indpit.m60.median.holm}} across the all-founder tests, and the other founder firms' gap is {{lh.close.pit.notstable.indpit.m60.median}}. At stable firms no gap to that pool can be told from chance (Table IA.45).

The mean and a profitability match put the stable firms ahead of their benchmarks, both by margins chance could produce. The mean, pulled up by a few large winners, puts stable founder firms {{lh.stable.sp.m60.gap.mean}} ahead of the S&P 500 at five years (p {{lh.stable.sp.m60.gap.mean|p}}). Against a firm matched on profitability, the median stable founder firm is {{lh.stable.roa.m60.gap.median}} ahead (p {{lh.stable.roa.m60.gap.median|p}}; Table IA.41). The checks on the six weeks around the news, the competitor rule and the case codes are in Internet Appendices B and I.

## 10. Discussion and limitations

If founders carried knowledge that outsiders lack, the stable firms in this sample would trail normal firms for years after the founder was fired (Section 2). No such shortfall appears. At no horizon is their gap to any benchmark reliable evidence of a loss or a gain, and their survival and profits, which do not depend on how the market priced the news, show no shortfall the data can confirm either (Tables 4 and 5). The smaller founder firms fall behind the broad benchmarks but not behind firms of their own size and book-to-market value, which is what one would expect if boards fired founders whose skills no longer fit.

The results have limits. Returns from the day after the news measure only what the market had not priced by then; over the six weeks to that day, which include the news, the median stable firm trails the S&P 500 by {{lh.stable.pre.sp.median|abs}} (Table 1, Panel F). Founder firms also fall a further {{tm.founder.p2_5.sp.mean|abs}} on average over trading days {{d_p2}} to {{d_p5}} (Holm p {{tm.founder.p2_5.sp.mean.holm}} across the return windows against the S&P 500; Internet Appendix J), a move the one-to-five-year portfolios do not isolate. We do not observe founders' ownership or voting control, and no comparison here identifies what would have happened had the board kept its founder. Nothing here tests the founder premium among firms whose founders stay [@fahlenbrach2009].

## 11. Conclusion

At large, long-listed firms, {{invest_usd}} invested the day after the board fires the founder ends a median {{lh.stable.sp.m12.gap.median.shortfall_usd|absusd}} ahead of the S&P 500 after one year and {{lh.stable.sp.m60.gap.median.shortfall_usd}} behind after five, and five years of share prices, survival and profits give no reliable sign of a loss. These are the firms where a founder's departure is easiest to tell apart from the other reasons firms fail. Their shares end five years behind the S&P 500, their industry, their closest competitors and firms of similar size and book-to-market value, but the evidence is too thin to call any of these gaps a loss (Table 3). Few of them go bankrupt, and their profitability does not fall measurably behind their competitors' (Tables 4 and 5). The smaller, younger founder firms do fall far behind their industry and, at five years, the S&P 500. But they do no worse than firms of their own size and book-to-market value, so their losses look like those of firms like them rather than the cost of losing a founder.

The rest of the record fits the other two predictions. If boards fire founders whose skills no longer fit the firm, the firm should do no worse once the founder has gone, and in share returns neither group of founder firms reliably trails firms like them. If the market prices the news once it is public, an investor who buys after it should earn nothing unusual, and none of the portfolios bought the day after the news earns a return over one to five years that can be told from zero (Table 6). The reason for a firing matters on the day of the news. In the three trading days around it, shares fall {{car.criminal.mm_m1p1.mean|abs}} when a chief executive is fired for fraud and {{car.conduct.mm_m1p1.mean|abs}} when one is fired over a personal scandal, about as much as after other firings. After a sex scandal the move is too small, on too few cases, to tell from chance (Table 7).

The lesson concerns where the founder premium comes from. Founder-led firms are valued more highly and have earned higher returns, and one reading is that founders know things no successor can learn. If so, the shareholders of an established firm that fires its founder should fall behind for years. At the firms studied here, five years of share prices, survival and profits reveal no such shortfall. Whatever the founder premium measures, on this evidence it is not a value that an established firm loses when its board pushes the founder out.

## Internet Appendix

### A. Sample construction and the case checks

The case checks are the core of the sample. AI research assistants, under written rules applied to every case, went through every one of the {{fa.n_checked}} founder departures the database codes as forced. The model coding that preceded them was made by an AI language model; its prompts and the code that calls it are in the replication package. For each case they recorded what happened, whether the departure was forced and when the news first came out. They also recorded why the board acted, who followed and what became of the founder. Each case cites the filings and press read, and the case files are in the replication package.

The check found three kinds of error, each corrected before the long-horizon design was recorded and before any result for the stable or other founder firms was computed (Table IA.1). Of the departures, {{fa.n_planned_dropped}} were planned successions, not dismissals: the founder stayed on as chairman and a chosen successor took over on a timetable (Table IA.2). Enron in {{case_enron_year}} is one; Kenneth Lay handed the post to Jeffrey Skilling, stayed chairman and returned as CEO after Skilling resigned. These cases leave every analysis and join no comparison group.

The database also codes some forced resignations as retirements. We read the evidence on all {{fa.n_retirements_scanned}} founder departures coded as retirements and checked every one with any sign of pressure. Three were forced. At J.D. Edwards in {{case_jde_year}} the board replaced Ed McVaney with an outsider. At Mednax in {{case_mednax_year}} Roger Medel stepped down under an agreement with the activist Starboard Value. At Cypress Semiconductor in {{case_cypress_year}} the board pressed T.J. Rodgers to make way for new management. They join the sample, and Table IA.32 reports the founder results before and after adding them. Another {{fa.n_forced_resign_unclear}} show pressure but no source says the board forced the exit, and they stay out.

Some dates were wrong. Where day 0 was the day the founder left office, not the day the news broke, the date moved to the first public report the check found. Where no report could be dated, the old date stayed and the case is flagged. A few reasons were recoded: two dismissals to fraud, one from fraud to personal conduct, and one from a boardroom coup to another reason.

Hired-CEO dismissals enter the results on all dismissals, so we drew {{fa.audit.hired.n}} of them at random and checked them with the same rules (Table IA.1). They held {{fa.audit.hired.planned}} planned successions and {{fa.audit.hired.redate}} wrong dates, against {{fa.audit.founder.planned}} planned successions among the {{fa.n_checked}} founder departures. Both sets of fixes enter every result. Founders the model coded as hired CEOs were also checked against Wikidata, which lists the founders of many firms. None of the CEOs at those firms was a founder, and those who share a founder's surname are heirs.

A rule can screen every dismissal for planned successions, founder or hired. It flags a dismissal announced {{screen_days}} days or more before the CEO left office. It also flags one whose notes say the CEO stayed chairman and name the chief operating officer or the president as successor. On the {{screen.validation.n_checked}} checked departures it finds {{screen.validation.flag.true_positives}} of the {{screen.validation.n_planned}} planned successions and flags {{screen.validation.flag.false_positives}} real dismissals.

With a sensitivity of {{screen.validation.flag.sensitivity}}, below the {{screen_sensitivity_req}} we required, the screen is a robustness check, not the main sample (Table IA.8).

<!-- TABLE:IA.1 -->

<!-- TABLE:IA.2 -->

Table IA.3 traces the dismissals from the CEO dismissal database to the samples, and Figure IA.1 counts them by year. Panel C of Table IA.3 shows how often the first review changed the model's codes.

The language model had coded {{b.model_founder_codes}} dismissals as founder removals. The first review checked these and the dismissals the model had left unclear, {{b.founders_reviewed}} in all: it confirmed {{b.founders_confirmed}}, rejected {{b.founders_rejected}} and added {{b.founders_added}} of the unclear ones. About half of the model's other personal-conduct codes turned out to be pay disputes, unexplained personal reasons or criminal charges.

The first review kept {{code.founder.share_kept}} of founder codes, {{code.fraud.share_kept}} of fraud and legal-violation codes and {{code.personal.share_kept}} of other personal-conduct codes. Appendix L reports an independent AI second coding of a random fifth of the codes.

![Figure IA.1. Dismissals per year](/static/reports/founder-ceo/figures/fig5_per_year.png)

*Figure IA.1. Dismissals per year.* Notes. Every dismissal in the database by year, {{sample_start}} to {{sample_end}}, by the database's dismissal type, whether or not the firm has share prices, less dismissals over fraud or other legal violation. The bars therefore total more than the paper's {{a.n_lr_forced}} dismissals with prices. The number above each bar counts the founders confirmed by the first review; the founder count in Table IA.3 also includes founders dismissed over fraud. The last year covers part of {{sample_end}}.

<!-- TABLE:IA.3 -->

The announcement tests of Section 8 and Table 7 depend on an accurate announcement date. The database gives one for about a third of departures; for the rest it gives only the day the CEO left office, which can come weeks after the news. A second date comes from the firm's 8-K, which a company must file within four business days of a CEO change. Where the database does give a date, the two agree within {{date_agree_days}} days in only {{redate_agree_3d_pct}}% of cases.

We call a dismissal well-dated when the database, or a dated source checked case by case, gives its announcement day. Of the {{a.n_lr_forced}} dismissals, {{a.n_forced}} are well-dated. The announcement tests use only these, and only the {{car.forced.mm_m1p1.mean|n}} of them with a price on every day of the window. Results over months and years use all {{a.n_lr_forced}} dismissals, because an error of a few days matters little over a year or more.

The well-dated dismissals are not a random draw. Compared with the others, they are at larger firms, follow a smaller fall over the prior year, and include more founders and personal scandals (Table IA.13). Founder and scandal dismissals were dated from 8-Ks, press releases and New York Times reports. Every founder dismissed over fraud or in a boardroom coup was also dated this way, before any of their returns was computed. Where a board first put the CEO on leave and removed the CEO later, the date is the announcement of the leave. The announcement fall survives reweighting the well-dated dismissals to resemble every dismissal (Table 7), and it survives a window of trading days {{d_wide0}} to {{d_wide1}} around every dismissal (Table IA.12).

Table IA.34 compares firms at the fiscal year-end before the departure. Dismissing firms are smaller and less profitable than retirement firms: the median market value is {{desc.forced.mcap.median}} billion dollars against {{desc.retired.mcap.median}}, and the median return on assets {{desc.forced.roa.median}} against {{desc.retired.roa.median}}. Their shares had also fallen over the preceding year (Table IA.4). These differences are why the long-run comparisons include two benchmarks of similar firms, the closest competitors and the size-and-value match (Section 4.1).

<!-- TABLE:IA.34 -->

### B. Competitors, balance and benchmarks

For the six weeks around the news (Section 7), this appendix sets each founder firm against five short-window benchmarks of normal firms. The first is the market index, the S&P 500 total return. The second is the industry average, the equal-weighted mean return of the other firms in the firm's industry that appear in the database of CEO departures (S&P {{index_size}} firms). The third and fourth are the closest competitor and the three closest, and the fifth is the profitability match. The size-and-value match of Section 4.1 serves only the long run.

A competitor shares the firm's 4-digit standard industrial classification (SIC) code, else its 3-digit code, else its Sharadar industry. Its market value is within {{size_band}} of the firm's at the fiscal year-end before. It had no recorded CEO change in the three years up to the dismissal. Among those firms, the closest competitor has the nearest buy-and-hold return over trading days {{d_prior0}} to {{d_prior1}}. The three closest competitors are the three nearest by the same rule, averaged.

The six-week window holds the stock from the close of trading day {{d_entry}} to the close of day {{d_ann1}}, so it covers the returns of days {{d_slide0}} to {{d_ann1}}. Within it, the run-up runs to day {{d_slide1}} and the announcement covers the last three days.

The dollar change is the firm's return minus the benchmark's, times the firm's market value at the start of the window, in {{dollar_year}} dollars. We test means with a one-sample t test and medians with the Wilcoxon signed-rank test.

Each benchmark answers a different version of the question. The market index and the industry say what the founder firm lost against the market and against firms in its line of business. They do not adjust for the decline that usually precedes a dismissal, and a typical stock lags an index that a few large winners lift. The competitors are chosen to adjust for that decline: each is a firm in the same industry and size band whose return over the year before was closest.

The five benchmarks therefore bracket the answer. The market index and the industry give the loss that a holder of the founder firm suffered against holding the market or the sector instead. The matched benchmarks ask a narrower question: how much worse the founder firm did than firms with a similar recent record. Where they record a smaller loss (Table IA.44), part of the loss against the market came with a decline that similar firms shared.

The closest competitor is the nearest match on that year, but it is one firm, and its own news moves the comparison. The average of the three closest competitors keeps the adjustment and averages away much of that noise. Among these short-window benchmarks we therefore lead with it, and report the single competitor beside it throughout. Averages of two, four and five competitors, by the same rule, are in Table IA.31.

Over the six weeks through the announcement, founder firms trail the market, the industry and the three closest competitors (Table IA.44). The six-week losses against these three benchmarks, {{fv.founder.sp.slideann.ret.mean|abs}}, {{fv.founder.ind.slideann.ret.mean|abs}} and {{fv.founder.pr3.slideann.ret.mean|abs}}, are each larger than chance easily produces on its own (t tests; Table IA.44). After the Holm adjustment across the five benchmarks, the p-values are {{fv.founder.sp.slideann.ret.mean.holm5_p}}, {{fv.founder.ind.slideann.ret.mean.holm5_p}} and {{fv.founder.pr3.slideann.ret.mean.holm5_p}} (Table IA.5).

Medians and dollars point the same way. The median founder firm trails its three closest competitors by {{fv.founder.pr3.slideann.ret.median|abs}} and its industry by {{fv.founder.ind.slideann.ret.median|abs}}. In {{dollar_year}} dollars, the median founder firm loses {{fv.founder.pr3.slideann.usd.median|abs}} against its three closest competitors and {{fv.founder.ind.slideann.usd.median|abs}} against its industry (Table IA.44).

Dollar totals tell the same story but rest on a few firms. Over the six-week window the founder firms lose {{fv.founder.sp.slideann.usd.total_bn|abs}} in all against the market index and {{fv.founder.ind.slideann.usd.total_bn|abs}} against their industry (Table IA.7). The largest single loss is {{fv.founder.sp.slideann.usd.largest_loss_share}} of the first total, so we read the medians per firm.

Against benchmarks matched on the firm's own record the loss is smaller. Against the firm matched on profitability it is {{fv.founder.roa.slideann.ret.mean|abs}} (p {{fv.founder.roa.slideann.ret.mean|p}}). Against the single closest competitor it is {{fv.founder.pr.slideann.ret.mean|abs}}, too little to tell from chance (p {{fv.founder.pr.slideann.ret.mean|p}}). The median founder firm ends {{fv.founder.pr.slideann.ret.median}} ahead of that competitor, a gap chance also easily produces (p {{fv.founder.pr.slideann.ret.median|p}}).

The slide before the news carries most of the loss. Over trading days {{d_slide0}} to {{d_slide1}}, founder firms lose {{fv.founder.pr3.slide.ret.mean|abs}} against their three closest competitors (p {{fv.founder.pr3.slide.ret.mean|p}}) and {{fv.founder.ind.slide.ret.mean|abs}} against their industry (Table IA.44).

The announcement adds little that can be told from chance. Over the three days around it, founder firms lose a further {{fv.founder.pr3.ann.ret.mean|abs}} against their three closest competitors (p {{fv.founder.pr3.ann.ret.mean|p}}) and {{fv.founder.sp.ann.ret.mean|abs}} against the market index (p {{fv.founder.sp.ann.ret.mean|p}}). These three days use only the dismissals dated to the day, so the two windows do not add up to the six-week figure; returns also compound. Investors may have anticipated the dismissal, or the slide may be the bad news that prompted it; the design cannot separate the two.

Table IA.35 restates the comparison as an investment. Invested six weeks before the announcement, {{invest_usd}} in the median founder firm is worth {{fvinv.founder.firm_ind.d1.median}} the day after. The same {{invest_usd}} in the median industry average is worth {{fvinv.founder.ind.d1.median}}. Each figure is the median of its own column, so the two need not come from the same firm.

<!-- TABLE:IA.35 -->

Over longer horizons the answer depends on the benchmark. Five years after the announcement, the median of the founder firms' buy-and-hold gaps to their industry average is {{lh.all.ind.m60.gap.median}} (p {{lh.all.ind.m60.gap.median|p}}). Against the S&P 500 it is a shortfall of {{lh.all.sp.m60.gap.median|abs}} (p {{lh.all.sp.m60.gap.median|p}}). Against the firm matched on profitability, the median founder firm ends {{lh.all.roa.m60.gap.median}} ahead, a gap chance could produce (Table IA.41).

For long-run returns the median is the better summary. Index comparisons can overstate the typical firm's loss when a few large winners lift the index while the typical stock lags it. Means mislead the other way. A few founder firms multiplied in value, which puts the mean five-year gap against the S&P 500 at {{lh.all.sp.m60.gap.mean|abs}} in their favour (Table IA.41). We therefore read the medians, and against the three closest competitors the five-year median gap, {{lh.all.pr3.m60.gap.median}}, is one chance could produce (p {{lh.all.pr3.m60.gap.median|p}}).

Within five years, {{exit.forced_founder.bankruptcy_5y}} of founder firms go bankrupt (Table IA.38). The founder group is too small to test this on its own; Internet Appendix F tests the gap for all dismissals against retirements.

For founders, {{fa.pairs.level.sic4}} competitors share the firm's 4-digit code. A broader match within the {{ff_industries}} Fama-French industries is reported as a robustness row (Table IA.8). The case check found many of its pairs were not real competitors: a broker beside an energy trader, a railcar maker beside a boat builder.

Table IA.5 gives the mean of Table IA.44 for every benchmark and window, with its {{ci_pct}} interval and the Holm adjustment across the five benchmarks. Over the six-week window the losses against the market index, the industry, the three closest competitors and the profitability-matched firm survive the Holm adjustment. The loss against the single closest competitor does not (p {{fv.founder.pr.slideann.ret.mean.holm5_p}}).

<!-- TABLE:IA.5 -->

Table IA.4 shows how close the closest competitor is before the dismissal. Founder firms fell {{fvbal.founder.prior12.firm.mean|abs}} over the year before and their closest competitors {{fvbal.founder.prior12.comp.mean|abs}}, while the S&P 500 rose {{fvprior.founder.sp.mean}}. For all dismissals the gap to the competitor is {{fvbal.forced.prior12.gap|abs}} on average (p {{fvbal.forced.prior12.gap|p}}). Retirement firms are matched to firms that rose as they did.

The three closest competitors are closer on the prior year. Founder firms fell {{fvbal3.founder.prior12.firm.mean|abs}} and the mean of their three closest competitors {{fvbal3.founder.prior12.comp.mean|abs}}. The gap is {{fvbal3.founder.prior12.gap}} on average (paired t p {{fvbal3.founder.prior12.gap|p}}; Table IA.4) and {{fvbal3.founder.prior12.gap_median}} at the median. The founder firms are somewhat larger than the average of the three, {{fvbal3.founder.mcap.firm.median_bn}} against {{fvbal3.founder.mcap.comp.median_bn}} in median market value, and their profitability is similar (Table IA.4).

Size is matched within half the firm's market value. Profitability is not matched: the median founder firm earns a return on assets of {{fvbal.founder.roa.firm.median}} in the year before, and its competitor {{fvbal.founder.roa.comp.median}}. The profitability match makes the opposite trade, and Table IA.44 reports the founder firm against both.

<!-- TABLE:IA.4 -->

Table IA.6 gives the return gap against the closest competitor for every group of departures, with fraud dismissals shown apart. Retirement firms keep pace with their competitors through the announcement. Dismissals in a boardroom coup lose {{fv.coup.pr.slideann.ret.mean|abs}} against competitors over those six weeks, and dismissals over a personal scandal {{fv.scandal.pr.slideann.ret.mean|abs}}. Fraud dismissals go on losing after the news: their median return gap is {{fv.fraud.pr.m12.ret.median}} at {{months_1y}} months.

<!-- TABLE:IA.6 -->

Table IA.7 gives the dollar change of the founder firm against every benchmark: medians, means and totals. Totals rest on a few very large firms; against the market index the founder total over the six-week window is {{fv.founder.sp.slideann.usd.total_bn}}.

<!-- TABLE:IA.7 -->

Table IA.8 gives the founder firm against its closest competitor under alternative codes and competitor rules, and Table IA.31 three further checks; Internet Appendix I discusses both.

<!-- TABLE:IA.8 -->

### C. The founder cases

The averages hide wide outcomes. Of the {{fa.n_kept}} founder dismissals kept, fraud cases included, {{fa.outcome.all.taken_over}} firms had been acquired and {{fa.outcome.all.bankrupt}} had entered bankruptcy within five years. Of those still listed, {{fa.outcome.all.gained}} had beaten their competitor by more than ten percentage points three years on, and {{fa.outcome.all.lost}} had trailed it by as much. The Outcome column of Table IA.9 gives these classes; its gap column also covers the acquired and bankrupt firms.

The case check also records how each dismissal happened. On the sources read, {{fa.push.pushed}} of the {{fa.n_kept}} founders were clearly dismissed, by a board vote, a demand to resign or a public disagreement. For the remaining {{fa.push.unclear}} the sources report a resignation without stated pressure.

Table IA.9 lists every founder dismissal kept, one row per case.

For each it gives the reason, how it happened, who followed, the three-year return against the competitor and what became of the founder. Table IA.10 counts the founders' fates and names the cases in the smaller groups.

<!-- TABLE:IA.9 -->

<!-- TABLE:IA.10 -->

The extremes are large. Jazz Pharmaceuticals and Chipotle Mexican Grill beat their competitors by the widest margins in the three years after their founders left. Calpine filed for bankruptcy weeks after the board removed Peter Cartwright, and Chesapeake Energy trailed its competitor after Aubrey McClendon's exit (Tables IA.9 and IA.17). A few such firms drive the founder long-run means, which is why the text reads medians.

Personal scandals divide the same way, from Wynn Resorts' rise to World Wrestling Entertainment's fall (Internet Appendix D). With only {{fr.founder_scandal.n_all}} founder scandal dismissals, these cases describe rather than test; Table IA.9 lists every founder dismissal.

The founders' later careers vary as widely (Table IA.10), and some do not stay gone. Jerry Moyes at Swift Transportation, Robert Rucker at Tile Shop and Michael Reger at Northern Oil & Gas each returned as CEO of the same firm within five years. Moyes did so by taking Swift private. In all, {{fa.fate.went_after_the_firm}} founders, Moyes among them, went after the firm through a proxy fight, a bid or a buyout (Table IA.10).

Others moved on: {{fa.fate.started_or_led_a_new_firm}} started or led a new company, among them David Neeleman, who founded Azul after JetBlue, and McClendon, who founded American Energy Partners. Of the founders, {{fa.fate.stayed_on_the_board}} kept a board seat or the chair for some time after the exit, and legal action named {{fa.fate.legal_action_naming_the_founder}}, most of them dismissed over fraud (Table IA.10).

### D. Founder dismissals by why the board acted

Table IA.38 sorts founder dismissals by why the board acted. Fraud or other legal violation accounts for {{frmix.founder_fraud.share}} of them and an event, a personal scandal or a boardroom coup, for {{frmix.founder_event.share}}. Most founders, {{fr.founder_other.n_all}} of the {{fr.founder_all.n_all}}, were dismissed over performance or another reason.

<!-- TABLE:IA.38 -->

Founders dismissed over fraud are outside the main sample. Over the three announcement days their shares fall {{fr.founder_fraud.mm_m1p1.mean|abs}} (Table IA.38), a figure that carries the news of the fraud as well as the news that the founder is gone.

It also understates one case. Trading in HealthSouth's shares was halted around the board's decision to put Richard Scrushy on leave in {{case_healthsouth_year}}. The Securities and Exchange Commission had charged the firm with inflating its earnings. The three days therefore record almost no fall, and the shares lost most of their value when trading resumed.

Against their closest competitor, founders dismissed over fraud lose {{fv.founder_fraud.pr.slideann.ret.mean|abs}} over the six-week window, a median {{fv.founder_fraud.pr.slideann.usd.median|abs}} per firm (Table IA.6). Of the {{fr.founder_fraud.n5}} followed for five years, {{fr.founder_fraud.delisted_5y}} were delisted and {{fr.founder_fraud.bankruptcy_5y.count}} went bankrupt, WorldCom among them.

The {{fr.founder_event.n_all}} founders dismissed over an event are {{fr.founder_scandal.n_all}} personal scandals and {{fr.founder_coup.n_all}} boardroom coups. Papa John's shares fell {{frcase.6523.car_m1p1|abs}} when John Schnatter stepped down after criticism of his public remarks. Wynn Resorts' shares rose {{frcase.8761.car_m1p1}} when Steve Wynn resigned after published allegations of sexual misconduct. World Wrestling Entertainment's (WWE) fell {{frcase.8370.car_m1p1|abs}} when Vince McMahon stepped back during the board's investigation.

The fourth scandal case came from the case check, which moved it from fraud to personal conduct. AdaptHealth's shares fell {{frcase.10360.car_m1p1|abs}} when the board put Luke McGee on unpaid leave in {{case_adapthealth_year}}.

After the coups against founders, the shares fell {{frcase.7374.car_m1p1|abs}} at PRG-Schultz. They rose {{frcase.7230.car_m1p1}} at RadiSys and {{frcase.9699.car_m1p1}} at Cara Therapeutics, and barely moved at Inter-Tel ({{frcase.1862.car_m1p1}}) and LCA-Vision ({{frcase.7327.car_m1p1}}). The case check moved AXT's case out of the coups: the sources point to an internal compliance review.

There are fewer event dismissals than the {{min_reason_cases}} we set, before computing any group, as the least that supports an average. We report no average for them, and their returns fall on both sides of zero.

The founders who left over a personal scandal went different ways against their competitors. Over the six weeks through the announcement Papa John's fell {{fvcase.6523.slideann.ret|pp}} behind its competitor and AdaptHealth {{fvcase.10360.slideann.ret|pp}}. Wynn Resorts gained {{fvcase.8761.slideann.ret|pp}} on its competitor.

Leaving fraud aside, {{exit.forced_founder.delisted_5y}} of founder firms are delisted within five years and {{exit.forced_founder.bankruptcy_5y}} go bankrupt (Table IA.38). Only {{exit.forced_founder.n5}} founder dismissals can be followed for five years. Of the {{fr.founder_event.n5}} event dismissals followed that long, {{fr.founder_event.delisted_5y.count}} firm was delisted, Inter-Tel in a takeover, and none went bankrupt. Papa John's and Wynn Resorts were still listed five years on.

### E. The announcement

The announcement return is the abnormal return over the three trading days from the day before the announcement (day {{d_ann0}}) to the day after it (day {{d_ann1}}). The abnormal return is the stock's return minus what the market model of equation (E.1) predicts from the market's return and the stock's own past relation to it.

$$AR_{it} = R_{it} - \hat\alpha_i - \hat\beta_i R_{mt}, \qquad CAR_i = AR_{i,-1} + AR_{i,0} + AR_{i,+1}. \tag{E.1}$$

Here $R_{it}$ is the stock's total return and $R_{mt}$ the market's. The coefficients come from trading days {{estimation_window_start}} to {{estimation_window_end}} before the announcement. We test the mean with the cross-sectional t [@kothari2007] and the standardized cross-sectional test of @boehmer1991, and the median with the Wilcoxon signed-rank test. For the six weeks before and the three months after, we subtract the market's return instead of using the market model. Shares slide before a dismissal, so a falling stock receives a negative $\hat\alpha$, and subtracting that negative trend afterwards would make ordinary returns look like a recovery.

The fall does not come from how dismissals are defined (Table 7, Panel C). Where the model coding agrees the exit was forced, the fall is {{strict.llm_yes.mm_m1p1.mean|abs}} (p {{strict.llm_yes.mm_m1p1.mean|p}}); where it is unclear, {{strict.llm_unclear.mm_m1p1.mean|abs}}; where it reads the exit as not forced, {{strict.llm_no.mm_m1p1.mean|abs}}. Reweighting the well-dated dismissals to resemble every dismissal gives {{dsel.ipw.mm_m1p1.mean|abs}}, and the five-factor model {{car.forced.ff5_m1p1.mean|abs}}.

Dating matters only because a late day 0 puts the news outside the three-day window. Over every dismissal, whatever its date source, the three-day fall is only {{rob.all_dates.forced.mm_m1p1.mean|abs}}. Widen the window to trading days {{d_wide0}} to {{d_wide1}} and every dismissal falls {{dsel.window.all.mm_m5p5.mean|abs}} (p {{dsel.window.all.mm_m5p5.mean|p}}), close to the well-dated dismissals' {{dsel.window.dated.mm_m5p5.mean|abs}} (Table IA.12).

After a dismissal over a personal scandal the shares fall {{car.conduct.mm_m1p1.mean|abs}} over the three days, against {{car.performance.mm_m1p1.mean|abs}} after other dismissals (Table 7). On its own, the fall across {{car.conduct.mm_m1p1.mean|n}} scandal dismissals is {{car.conduct.mm_m1p1.mean|sig}} (p {{car.conduct.mm_m1p1.mean|p}}). With size, the prior year's return and the year held constant, the gap between the two is {{regc.car_m1p1.conduct}} (Table IA.12).

Too few scandal dismissals are dated to tell the two falls apart with confidence. The raw gap of {{equiv.scandal_gap.mm_m1p1.diff}} is {{cardiff.conduct_vs_performance.mm_m1p1.diff_mean|sig}} (p {{cardiff.conduct_vs_performance.mm_m1p1.diff_mean|p}}). Its {{ci_pct}} interval runs from {{equiv.scandal_gap.mm_m1p1.ci95_low}} to {{equiv.scandal_gap.mm_m1p1.ci95_high}}, and the test would detect only gaps of about {{equiv.scandal_gap.mm_m1p1.mde}}.

After a dismissal over fraud or other legal violation the shares fall {{car.criminal.mm_m1p1.mean|abs}}, {{cardiff.conduct_vs_criminal.mm_m1p1.diff_mean}} more than after a personal scandal (p {{cardiff.conduct_vs_criminal.mm_m1p1.diff_mean|p}}, n = {{cardiff.conduct_vs_criminal.mm_m1p1.diff_mean|n}}). That fall measures more than the dismissal, because a fraud dismissal is often announced with the fraud itself. Its three-day fall carries the news that the accounts or the business were wrong, as well as the news that the CEO is gone.

A scandal dismissal may be followed by little because the market priced the scandal when it first broke. To check, we searched the New York Times Archive for personal misconduct by sitting CEOs of the sample's firms and checked each report against the article (Table IA.16). The search finds {{scandal.n_events}} scandals. In {{scandal.n_departed}} the CEO left within a year; in {{scandal.n_kept}} the board kept them, among them Jeff Bezos at Amazon and Bobby Kotick at Activision Blizzard.

Over the three trading days around the first press report, the shares of the {{scandal.all.first_report.car_m1p1.mean|n}} scandal firms with prices fell {{scandal.all.first_report.car_m1p1.mean|abs}} against the market. They fell {{scandal.departed.first_report.car_m1p1.mean|abs}} where the CEO later left and {{scandal.kept.first_report.car_m1p1.mean|abs}} where the board kept them, too few cases to tell apart. The search finds only {{scandal.n_known_firings_found}} of the database's dismissals over a personal scandal, mostly at the largest firms. These cases describe prominent scandals and are too few and too unusual for a test.

Against competitors the contrast is the same. Over the three days a scandal dismissal loses {{fv.scandal.pr.ann.ret.mean|abs}} and a fraud dismissal {{fv.fraud.pr.ann.ret.mean|abs}}. The gap of {{fvdiff.scandal_vs_fraud.pr.ann.ret.diff}} is statistically significant (Welch t, p {{fvdiff.scandal_vs_fraud.pr.ann.ret.diff|p}}; the group means are in Table IA.6). Over the six weeks through the announcement a fraud dismissal loses {{fv.fraud.pr.slideann.ret.mean|abs}}, or {{fv.fraud.pr.slideann.usd.median|abs}} at the median firm.

Table IA.11 gives the founder firm's abnormal return over three announcement windows. Over days {{d_ann0}} to {{d_ann1}} it is {{car.forced_founder.mm_m1p1.mean}} (p {{car.forced_founder.mm_m1p1.mean|p}}), against {{car.forced.mm_m1p1.mean}} for every dismissal.

<!-- TABLE:IA.11 -->

Table IA.12 changes one thing at a time against the main tables. With the five-factor model plus momentum, the personal-scandal gap is {{rob.conduct_vs_performance_ff5.m1p1.diff_mean}}. Returns minus the market, with no estimated model, give {{rob.forced.ma_m1p1.mean}} over the three days. Using every dismissal, whatever its date source, gives {{rob.all_dates.forced.mm_m1p1.mean}}.

Table 7, Panel C, already splits the dismissals by how the model coding reads them. Excluding {{crisis_y0}} and {{crisis_y1}} gives {{rob.forced_excl_crisis.mm_m1p1.mean}}, and dropping dismissals coded as leaving for a new job gives {{rob.forced_excl_newopp.mm_m1p1.mean}}.

The long-run results do not depend on how delisting returns are set. With every delisting return at zero, the median three-year return against the market is {{rob.bhar_dl0.forced.3y.median}}, and setting every delisting that is not a takeover to minus {{delist_worst}} gives {{rob.bhar_dlworst.forced.3y.median}}. When no firm meets the size band the nearest firm in size is the match ({{h.relaxed_matches}} matches); using only matches within the band, the median three-year matched return is {{rob.mbhar_strict_matches.3y.median}}.

For departures from {{pre_start}} to {{pre_end}}, before daily prices for delisted firms exist, we use the five-year return graphs that firms print in their proxy statements. Of these departures, {{pre.events_with_tsr}} have a usable graph, including {{pre.n_forced}} dismissals, and {{pre.forced_vs_retired.abn_tsr_3y.diff_median|n}} cover the three years the comparison needs. The median three-year return against the firm's own reported index is {{pre.forced.abn_tsr_3y.median}} after dismissals and {{pre.retired.abn_tsr_3y.median}} after retirements. Only firms still filing three years later enter this check.

<!-- TABLE:IA.12 -->

Table IA.13 compares the well-dated dismissals with the others. The well-dated firms are larger, with a median market value of {{dsel.mcap_m1.dated}} billion dollars against {{dsel.mcap_m1.undated}}, and fell less over the prior year. They are also more recent, with a median year of {{dsel.year.dated}} against {{dsel.year.undated}}, and fewer of them are delisted within five years. Reweighting them to resemble every dismissal leaves the announcement return almost unchanged (Table 7).

<!-- TABLE:IA.13 -->

Table IA.14 gives the return before, at and after the announcement for each group of departures.

<!-- TABLE:IA.14 -->

Table IA.15 and Figure IA.2 split the dismissals by the reason coded for them. After a Holm adjustment for testing every reason, two falls remain larger than chance easily produces (Table IA.15). Where a push was described as a retirement or ill health the fall is {{car.reason.retirement_or_health.mm_m1p1.mean|abs}} (Holm p = {{car.reason.retirement_or_health.mm_m1p1.holm_p}}). Where the CEO was coded as leaving for a new job it is {{car.reason.new_opportunity.mm_m1p1.mean|abs}} (Holm p = {{car.reason.new_opportunity.mm_m1p1.holm_p}}). After other personal conduct it is {{car.reason.other_personal_conduct.mm_m1p1.mean|abs}} (Holm p = {{car.reason.other_personal_conduct.mm_m1p1.holm_p}}), a fall that does not survive the adjustment; nor do performance and the other reasons.

<!-- TABLE:IA.15 -->

![Figure IA.2. The announcement return by the reason the board acted](/static/reports/founder-ceo/figures/fig4_reasons.png)

*Figure IA.2. The announcement return by the reason the board acted.* Notes. Mean abnormal return over trading days {{d_ann0}} to {{d_ann1}} by the coded reason, well-dated dismissals, with {{ci_level}}% intervals; reasons with at least {{min_reason_cases}} dismissals. Table IA.15 gives the numbers.

Table IA.16 lists each scandal the New York Times search found, grouped by whether the board kept its CEO, with the return around the first report. The boards that kept their CEO include News Corp, Goldman Sachs, Amazon and Activision Blizzard; those whose CEO left include Boeing, Hewlett-Packard, Intel and McDonald's. Sexual relationships and harassment allegations appear on both sides. Table IA.17 lists the founders dismissed at the largest firms, with the return at the announcement and what became of the firm.

<!-- TABLE:IA.16 -->

<!-- TABLE:IA.17 -->

### F. Survival, returns, profits and the board

In this appendix the market is the whole US stock market (the Fama-French market return), not the S&P 500 of Sections 5 to 7. Dismissing firms decline before the board acts, fall again at the announcement and fail more often afterwards (Figure IA.6 and Figure IA.4).

Over the run-up, trading days {{d_slide0}} to {{d_slide1}}, they lag the whole US market by {{drift.forced.pre_m30m2.mean|abs}}, while retirement firms move with it (Table IA.14). Over the three trading days around the announcement they fall a further {{car.forced.mm_m1p1.mean|abs}} (Table 7). In the three months that follow their mean return cannot be told from the market's (Figure IA.6).

![Figure IA.6. Cumulative return minus the market around a dismissal, trading days {{fig_d0}} to {{fig_d1}}](/static/reports/founder-ceo/figures/fig1_event_time.png)

*Figure IA.6. Cumulative return minus the market around a dismissal, trading days {{fig_d0}} to {{fig_d1}}.* Notes. Cumulative return minus the market from trading day {{fig_d0}} to day {{fig_d1}} around the announcement (day 0), well-dated dismissals with every day of the window. Panel (a) shows means, with the {{ci_pct}} confidence band for dismissals; the grey band marks days {{d_ann0}} to {{d_ann1}}. Panel (b) shows medians, so that one firm cannot move a small group's line. The lines sum daily returns, so their end points differ slightly from the window returns of Table IA.14.

Against their closest competitors, dismissing firms lose {{fv.forced.pr.slideann.ret.mean|abs}} over the six-week window and retirement firms {{fv.retired.pr.slideann.ret.mean|abs}}. The difference is statistically significant (Welch t, p {{fvdiff.forced_vs_retired.pr.slideann.ret.diff|p}}; the group means are in Table IA.6). In {{dollar_year}} dollars the median dismissing firm loses {{fv.forced.pr.slideann.usd.median|abs}} over the six weeks.

The modest announcement return comes after a slide and is followed by a high rate of failure. Within five years {{exit.forced.delisted_5y}} of dismissing firms have been delisted, against {{exit.retired.delisted_5y}} after a retirement (Table IA.37 and Figure IA.4). Most of the difference is bankruptcy: {{exit.forced.bankruptcy_5y}} of dismissing firms go bankrupt, against {{exit.retired.bankruptcy_5y}}.

![Figure IA.4. Within five years, {{exit.forced.delisted_5y}} of dismissing firms are delisted](/static/reports/founder-ceo/figures/fig3_exits.png)

*Figure IA.4. Within five years, {{exit.forced.delisted_5y}} of dismissing firms are delisted.* Notes. Cumulative share of firms delisted, by month after the announcement, for firms with a complete {{months_5y}}-month horizon: (a) for any reason, (b) in bankruptcy. Most of the rest are takeovers; Table IA.37 gives the shares.

Dismissing firms were weaker beforehand, and the difference persists within size bands (Table IA.36). Controls for size, profitability, debt, distress and the prior year's return reduce the delisting difference to {{reg.exit5c.gone.forced}}, which is still larger than chance easily produces (Table IA.37). A board may dismiss the CEO of a firm it already expects to fail, so this difference does not identify an effect of the dismissal.

<!-- TABLE:IA.36 -->

<!-- TABLE:IA.37 -->

Against a matched firm of the same industry, size and profitability, the median dismissing firm trails by {{mbhar.forced.1y.median|abs}} after one year (p {{mbhar.forced.1y.median|p}}; Figure IA.5). At three and five years the median gaps are {{mbhar.forced.3y.median}} and {{mbhar.forced.5y.median}}, with p {{mbhar.forced.3y.median|p}} and {{mbhar.forced.5y.median|pv}} (Table IA.20). So after the first year, prices record no further loss that can be told from chance, despite the higher rate of failure.

![Figure IA.5. Against the market the long run looks poor; against a matched firm, after the first year, it does not](/static/reports/founder-ceo/figures/fig2_long_run.png)

*Figure IA.5. Against the market the long run looks poor; against a matched firm, after the first year, it does not.* Notes. Median buy-and-hold return minus the market, month {{m_first}} to month {{months_5y}} after the announcement, in months of {{trading_days_per_month}} trading days from day {{d_post0}}, all dismissals. Diamonds mark the median return against a matched firm at {{m12}}, {{m36}} and {{m60}} months; Table IA.20 gives the numbers.

After a retirement, {{exit.retired.delisted_5y}} of firms are delisted: {{exit.retired.acquired_5y}} are taken over and {{exit.retired.bankruptcy_5y}} go bankrupt. So most of the gap between the two groups is bankruptcy. Takeovers are the larger share in both groups.

Small firms fail more often, and dismissing firms are smaller, so Table IA.36 compares firms of similar size. In the smallest band, under {{size_small_usd}} in market value, {{exit.forced.size_small.bankruptcy_5y}} of dismissing firms go bankrupt within five years, against {{exit.retired.size_small.bankruptcy_5y}} of retirement firms. Above {{size_mega_usd}} the bankrupt shares are {{exit.forced.size_mega.bankruptcy_5y}} and {{exit.retired.size_mega.bankruptcy_5y}}. Dismissing firms are delisted more often in every band (Table IA.36).

Some firms were already failing when the CEO left: for {{exit.forced.early_bankruptcy_n}} of them a bankruptcy was recorded within {{early_bankrupt_days}} days of the announcement, as at Sears and Dana. Setting those aside, {{exit.forced.after.delisted_5y}} of dismissing firms are delisted within five years and {{exit.forced.after.bankruptcy_5y}} go bankrupt.

Much of the gap goes with weakness that was there before the dismissal. With controls for size and profitability, dismissing firms are {{reg.exit5.gone.forced}} more likely than retirement firms to be delisted within five years (Table IA.37). Adding the prior year's return, debt, book-to-market, a distress score and a loss flag lowers the gap to {{reg.exit5c.gone.forced}} (p {{reg.exit5c.gone.forced|p}}). Of that gap, {{reg.exit5c.bankrupt.forced}} is bankruptcy. Debt is the strongest predictor among these controls (Table IA.18). The dismissal need not cause what remains: a board may fire the CEO of a firm it already expects to struggle.

The remaining gap survives further checks (Table IA.18). A survival model counts every month a firm is followed, including firms followed for less than five years. With every control, the model's hazard ratio is {{cox.gone.full.forced_hr}} (p {{cox.gone.full.forced_hr|p}}): the monthly rate at which dismissing firms leave the market, divided by the rate for retirement firms. Where the model coding agrees the exit was forced, the controlled gap is {{strict.reg.gone.yes}} (p {{strict.reg.gone.yes|p}}). Against their own matched firms it is {{exitdiff.forced_vs_ctrl.delisted_5y}}.

Against its matched firm, the median dismissal firm's buy-and-hold return is {{mbhar.forced.1y.median}} after one year (p {{mbhar.forced.1y.median|p}}). After three and five years it is {{mbhar.forced.3y.median}} and {{mbhar.forced.5y.median}}, both too small to tell from chance on the Wilcoxon test (Table IA.20). The means at three and five years, {{mbhar.forced.3y.mean}} and {{mbhar.forced.5y.mean}}, are positive, so against matched firms the long-run record shows no clear loss.

Neither mean is statistically significant with the skewness-adjusted t test (Table IA.20). A few large winners pull the mean above the median, so the median and a risk-adjusted portfolio return are the measures we read.

A risk-adjusted portfolio finds no extra loss over the first three years (Table IA.19). An alpha is the monthly return that market, size, value, profitability, investment and momentum risks do not explain. A portfolio holding every firm in its first three years after a dismissal earns an alpha of {{alpha.forced.ew.36m}} a month. Its {{ci_pct}} interval runs from {{alpha.forced.ew.36m.ci_low}} to {{alpha.forced.ew.36m.ci_high}} a month. Against a portfolio of retirement firms the difference is {{alphadiff.forced_vs_retired.ew.36m}} a month (p {{alphadiff.forced_vs_retired.ew.36m|p}}).

The personal-scandal portfolio earns {{alpha.conduct.ew.36m}} a month (p {{alpha.conduct.ew.36m|p}}), on about a dozen firms at a time, so one or two firms can drive it.

Profits fall in the year of the dismissal and then recover. In the fiscal year of the departure, return on assets falls {{roa.forced.abn_d_0.median|abs}} percentage points against the matched firm (p {{roa.forced.abn_d_0.median|p}}; Table IA.21 and Figure IA.3). By fiscal year {{fy_plus2}} the median gap is {{roa.forced.abn_d_2.median}} percentage points, on the firms still filing.

A dismissal may come with a wider change in who governs the firm, which would appear on the board. The proxy statement, the annual filing that lists the directors standing for election, records the board before and after a dismissal. Of the directors named in the last proxy statement before a dismissal, {{board.forced.director_turnover.mean}} are missing from the first one filed about two years later. After a retirement the share is {{board.retired.director_turnover.mean}} (Table IA.22). The measure counts every director who disappears, matched on surname and first initial; a proxy does not say whether a director resigned, was not nominated again or lost a vote.

Two years later a dismissed founder is still a director at {{board.forced_founder.founder_stays.mean}} of the {{board.forced_founder.founder_stays.mean|n}} firms with both proxy statements, against {{board.forced_nonfounder.ceo_stays_director.mean}} for other dismissed CEOs and {{board.retired.ceo_stays_director.mean}} for a retired CEO (Table IA.22). These results cover the {{g.events_with_board_data}} departures whose firms filed a proxy statement both before and about two years after.

<!-- TABLE:IA.18 -->

<!-- TABLE:IA.19 -->

<!-- TABLE:IA.20 -->

<!-- TABLE:IA.21 -->

![Figure IA.3. Profits and the board after the dismissal](/static/reports/founder-ceo/figures/fig6_roa_board.png)

*Figure IA.3. Profits and the board after the dismissal.* Notes. (a) Median change in return on assets from fiscal year {{fy_minus1_ascii}}, minus the same change at the matched firm, in percentage points, fiscal years {{fy_zero}} to {{fy_post3}}. (b) About two years after the departure, three shares: pre-departure directors not named in the later proxy, firms with a separate chair and CEO, and firms where the departing CEO is still a director. Dismissals are red and retirements grey; the diamond marks dismissed founders.

<!-- TABLE:IA.22 -->

### G. Founder firms and their competitors

Table IA.23 lists each founder dismissal with its closest competitor, the industry of each and the level at which they match. Of the {{fa.n_kept}} founder dismissals, {{fa.pairs.level.sic4}} are matched within the same 4-digit industry and {{fa.pairs.level.none}} have no competitor.

<!-- TABLE:IA.23 -->

### H. Growth after the dismissal

Share returns may miss a slow loss of growth, so we test growth directly (Table IA.39). Growth is measured from as-reported annual statements over fiscal years {{fy_pre}} to {{fy_post5}} around the year of the dismissal. The outcomes are revenue growth, asset growth, market value growth, R&D to sales, capital spending to assets, return on assets and gross margin. The data do not hold employee numbers.

Each outcome is a difference-in-differences. We take the firm's change from before the dismissal (years {{fy_pre}} to {{fy_pre1}}) to after it (year {{fy_pre1}} to year {{fy_post3}} or {{fy_post5}}). We then subtract the same change at the closest competitor of Internet Appendix B, or at the median firm of the industry. A firm that was already slowing before the dismissal is therefore not counted as a new loss.

A firm that went bankrupt, or that a regulator delisted, stays in the sample with revenue growth of {{delist_bankrupt_signed}}, and results are reported with and without those firms. A firm that was taken over leaves at the takeover and is counted (Table IA.28). We test medians with the Wilcoxon signed-rank test.

Against the industry, revenue growth slows. Through the third year, the median founder firm's revenue growth slows by {{fg.founder.ind.rev.y3.median|abs}} a year more than at its industry's median firm (p {{fg.founder.ind.rev.y3.median|p}}; Table IA.39). Through the fifth year the slowdown is {{fg.founder.ind.rev.y5.median|abs}}, a gap chance could produce (p {{fg.founder.ind.rev.y5.median|p}}).

Against the closest competitor, no slowdown can be told from chance. The change in the median founder firm's revenue growth differs from its competitor's by {{fg.founder.pr.rev.y3.median}} a year, a gap chance easily produces (p {{fg.founder.pr.rev.y3.median|p}}). Both slowed sharply. The founder firms' revenue grew {{fg.founder.firm.rev.y3.pre.median}} a year before the dismissal and {{fg.founder.firm.rev.y3.post.median}} after it; their competitors, chosen on a similar prior year, slowed from {{fg.founder.comp.rev.y3.pre.median}} to {{fg.founder.comp.rev.y3.post.median}} (Table IA.26).

Investment points the same way. Against the industry, the founder firm's capital spending to assets falls by {{fg.founder.ind.capex.y5.median|abs}} by the fifth year (p {{fg.founder.ind.capex.y5.median|p}}). Against the competitor the change is {{fg.founder.pr.capex.y5.median}}, which chance could produce (Table IA.39). The founder tests have little power: only {{fg.founder.pr.rev.y3.count}} founder firms and their competitors both file in the third year.

<!-- TABLE:IA.39 -->

Counting failed firms does not change the result against the competitor. By the fifth year, {{fgatt.founder.p5.bankrupt}} founder firms had gone bankrupt and {{fgatt.founder.p5.acquired}} had been taken over (Table IA.28). With failed firms at {{delist_bankrupt_signed}}, the median founder firm differs from its competitor by {{fg.founder.pr.rev_att.y3.median}} a year through the third year (p {{fg.founder.pr.rev_att.y3.median|p}}; Table IA.39).

Growth after a scandal dismissal is no weaker than after other dismissals by more than chance allows. Through the third year, the change in the median firm's revenue growth differs from its competitor's by {{fg.scandal.pr.rev.y3.median}} a year (p {{fg.scandal.pr.rev.y3.median|p}}; Table IA.40). Dismissals over sexual misconduct or a relationship are too few to average; Table IA.30 names each one.

<!-- TABLE:IA.40 -->

Tables IA.24 and IA.25 report every outcome and horizon behind Tables IA.39 and IA.40. For founders, Table IA.24 sets each against the competitor and against the industry median.

<!-- TABLE:IA.24 -->

Against the industry, founder firms spend less on capital through the fifth year and grow revenue more slowly through the third (Table IA.24); the slower growth of assets, and of revenue by the fifth year, cannot be told from chance. Their market value recovers from its earlier fall: to the third year it grows {{fg.founder.ind.mcap.y3.median}} a year faster than the industry's median firm (Table IA.24). Against the closest competitor no outcome moves by more than chance allows. The difference between the two benchmarks is the one Table IA.39 shows: the competitor had a similar record before the dismissal, and the industry did not.

Table IA.25 gives the same tests for dismissals over a personal scandal against other dismissals, every outcome against the competitor and the industry median. After a scandal dismissal, the median firm's revenue growth to the third year changes by {{fg.scandal.pr.rev.y3.median}} a year against its competitor and {{fg.scandal.ind.rev.y3.median}} against its industry. After other dismissals the two changes are {{fg.nonscandal.pr.rev.y3.median}} and {{fg.nonscandal.ind.rev.y3.median}}.

Against the competitor the gap in medians between the two groups is {{fgdiff.scandal_vs_nonscandal.pr.rev.y3.diff_median}}, a gap chance easily produces (p {{fgdiff.scandal_vs_nonscandal.pr.rev.y3.diff_median|p}}). Against the industry it is {{fgdiff.scandal_vs_nonscandal.ind.rev.y3.diff_median}}, which chance could also produce (p {{fgdiff.scandal_vs_nonscandal.ind.rev.y3.diff_median|p}}). Scandal firms, like founder firms, slow against their industry more than against a competitor with a similar recent record.

<!-- TABLE:IA.25 -->

Table IA.26 gives the levels behind these tests: each outcome before and after the dismissal, for the firm and for its competitor. Founder firms grew {{fg.founder.firm.rev.y3.pre.median}} a year before the dismissal and {{fg.founder.firm.rev.y3.post.median}} after it, while their competitors grew {{fg.founder.comp.rev.y3.pre.median}} and {{fg.founder.comp.rev.y3.post.median}}. The tests compare changes, not levels, so a firm already slowing is not counted as a new loss.

<!-- TABLE:IA.26 -->

Table IA.28 counts what became of the firms, by fiscal year rather than by the months of Table 4. Of the {{fg.founder.n_base}} founder firms with revenue in the year before the dismissal, {{fgatt.founder.p5.filing}} still file in the fifth fiscal year. By then {{fgatt.founder.p5.bankrupt}} have gone bankrupt and {{fgatt.founder.p5.acquired}} have been taken over.

<!-- TABLE:IA.28 -->

Table IA.27 shows the growth of Table IA.26 year by year. With revenue set to {{index_base}} in the year before the dismissal, the median founder firm stands at {{fgpath.founder.firm.p5.median}} in the fifth year and its competitor at {{fgpath.founder.comp.p5.median}}. Each year uses the pairs that both file in it, so later years hold fewer and stronger firms.

<!-- TABLE:IA.27 -->

Table IA.29 reports every outcome in means: for founders, the change against the competitor with its interval; for personal scandals, the difference from other dismissals, with the coefficient with controls. Raw means of the ratios are moved by a few firms with very small sales or assets, so the text reads medians and the winsorised columns.

<!-- TABLE:IA.29 -->

Table IA.30 names the dismissals over sexual misconduct or a relationship, which are too few for an average.

<!-- TABLE:IA.30 -->

### I. Further checks on the competitor benchmark

The single closest competitor is the one benchmark against which the founder firm's loss cannot be told from chance, and that result depends on how the competitor is chosen (Table IA.8). With the broad industry match and the database codes, founder firms trail their competitor by {{h1v.d34.fv.founder.pr.slideann.ret.mean|abs}} over the six-week window (p {{h1v.d34.fv.founder.pr.slideann.ret.mean|p}}). With the case-checked founder codes the gap is {{h1v.d37old.fv.founder.pr.slideann.ret.mean|abs}} (p {{h1v.d37old.fv.founder.pr.slideann.ret.mean|p}}).

With the narrower match used here, the gap is {{h1v.unc.fv.founder.pr.slideann.ret.mean|abs}} before the founder corrections and {{h1v.d37.fv.founder.pr.slideann.ret.mean|abs}} after them, and chance could produce either. With every correction, the paper's sample, it is {{fv.founder.pr.slideann.ret.mean|abs}} (Table IA.44).

Three further checks, added after the main results were known, follow (Table IA.31). For the founders whom the case check found clearly forced out, the loss against the closest competitor is {{fvrob.pushed.founder.pr.slideann.ret.mean|abs}} (p {{fvrob.pushed.founder.pr.slideann.ret.mean|p}}). For pairs within the same 4-digit SIC code it is {{fvrob.sic4.founder.pr.slideann.ret.mean|abs}} (p {{fvrob.sic4.founder.pr.slideann.ret.mean|p}}).

The third check varies the number of competitors averaged: the loss can be told from chance whenever two or more are averaged, and it is larger the more are averaged, though on fewer firms. With the two closest competitors the loss is {{fv.founder.pr2.slideann.ret.mean|abs}} (p {{fv.founder.pr2.slideann.ret.mean|p}}). With four it is {{fv.founder.pr4.slideann.ret.mean|abs}} (p {{fv.founder.pr4.slideann.ret.mean|p}}), and with five {{fv.founder.pr5.slideann.ret.mean|abs}} (p {{fv.founder.pr5.slideann.ret.mean|p}}). Only against the single competitor, which carries one firm's own news, is the loss one that chance could produce (Table IA.31).

A rule-based screen for planned successions, run on every dismissal, finds {{screen.validation.flag.true_positives}} of the {{screen.validation.n_planned}} planned successions among the checked cases, a sensitivity of {{screen.validation.flag.sensitivity}}, below the {{screen_sensitivity_req}} we required. We therefore report it only as a robustness check; with the screen the founder firm trails its closest competitor by {{h1v.scr.fv.founder.pr.slideann.ret.mean|abs}} (Table IA.8).

Winsorising the returns at {{winsor_low}} and {{winsor_high}} changes the six-week means little (Table IA.5). The growth results hold in means (Table IA.29). Through the third year, the change in the founder firm's revenue growth differs from its competitor's by {{fg.founder.pr.rev.y3.mean}} a year on average.

<!-- TABLE:IA.31 -->

Table IA.32 compares the founder results before and after the {{fa.n_forced_resign_added}} forced resignations that the database codes as retirements join the sample.

<!-- TABLE:IA.32 -->

### J. When the market prices the news

Section 6 asks what an investor earns over years. This appendix asks when, within the first days, the price moves. We time each dismissal by the moment its 8-K was accepted by EDGAR, in New York time. The first tradeable day is the announcement day for a release before the close and the next day for a release after it.

For dismissals in general, the shares gap down at the first trade, and a slower drift follows (Table IA.33). When the release comes before the open, the shares open {{tm.forced.bycls.before_open.gap.sp.mean|abs}} lower against the S&P 500; when it comes after the close, {{tm.forced.bycls.after_close.gap.sp.mean|abs}} lower (Table IA.33). The rest of that trading day adds {{tm.forced.bycls.before_open.day.sp.mean|abs}} and {{tm.forced.bycls.after_close.day.sp.mean|abs}} more; chance could produce either move (p {{tm.forced.bycls.before_open.day.sp.mean|p}}; p {{tm.forced.bycls.after_close.day.sp.mean|p}}).

Minute prices agree: from the first trade after the release to the close, the further move is {{tm.forced.minute.close.mean}} (N = {{tm.forced.minute.close.mean|n}}). The next day adds a fall of {{tm.forced.t1.sp.mean|abs}} (Holm p {{tm.forced.t1.sp.mean.holm}} across the return windows against the S&P 500). Six months on, the median dismissing firm trails the S&P 500 by {{tm.forced.p6m.sp.median|abs}} (p {{tm.forced.p6m.sp.median|p}}).

A portfolio holding each dismissing firm for six months after the first tradeable day earns a six-factor alpha of {{tm.forced.ctime.126.ff6}} (p {{tm.forced.ctime.126.ff6|p}}). Summed over six months that is {{tm.forced.ctime.126.ff6.total}}, on about {{tm.forced.ctime.126.ff6.firms}} firms at a time, before the borrowing costs a short seller would pay.

For founders the reaction is front-loaded and uneven. Over the run-up, trading days {{d_slide0}} to {{d_slide1}}, founder firms trail the S&P 500 by {{tm.founder.runup.sp.mean|abs}} (p {{tm.founder.runup.sp.mean|p}}).

Table IA.14 gives a smaller run-up because it sums daily returns against the whole market up to the recorded date, not the first tradeable day. Table IA.44 gives a larger one, {{fv.founder.sp.slide.ret.mean|abs}}, because it covers every founder dismissal, including those not dated to the day.

On the first tradeable day the mean fall is {{tm.founder.t0.sp.mean|abs}}, but the median firm moves {{tm.founder.t0.sp.median}}, so a few large falls carry the mean.

Once the number of rules tried is allowed for, no founder trading rule built on the public release earns a return that can be told from chance. Shorting at the first open after the release and holding five days earns {{tm.founder.rule.known.open.5.mean}}, or {{tm.founder.rule.known.open.5.net50}} after a {{cost_bp}} basis point round trip (Holm p {{tm.founder.rule.known.open.5.mean.holm}}; N = {{tm.founder.rule.known.open.5.mean|n}}). The test could detect only an effect of about {{tm.founder.rule.known.open.5.mean.mde}}, so a gain of that size can be neither confirmed nor ruled out.

Founder firms do fall further on days {{d_p2}} to {{d_p5}} (Holm p {{tm.founder.p2_5.sp.mean.holm}} across the return windows against the S&P 500). The fall can be told from chance only where the release time is unknown: those {{tm.founder.bycls.unknown.p2_5.sp.mean|n}} dismissals lose {{tm.founder.bycls.unknown.p2_5.sp.mean|abs}} (p {{tm.founder.bycls.unknown.p2_5.sp.mean|p}}).

The {{tm.founder.bycls.before_open.p2_5.sp.mean|n}} released before the open lose about as much, {{tm.founder.bycls.before_open.p2_5.sp.mean|abs}}, a loss chance could produce on so few cases (p {{tm.founder.bycls.before_open.p2_5.sp.mean|p}}), so a slow drift after the news cannot be ruled out either.

Over longer holds a founder firm bought after the news ends level with the market. Held twelve months from the day after the announcement, {{invest_usd}} in the median founder firm becomes {{lh.all.sp.m12.inv_firm.median}}, against {{lh.all.sp.m12.inv_bench.median}} in the S&P 500 (Table IA.41). A portfolio of all founder firms held twelve months has a six-factor alpha of {{lh.all.cal.ff6.12m}} a month. It holds about {{lh.all.cal.ff6.12m.firms}} firms at a time, and chance could produce the estimate (p {{lh.all.cal.ff6.12m|p}}; Table 6).

The timing rests on the 8-K acceptance time, the latest moment the news could have been public; some news broke earlier. Of the {{tm.forced.n}} well-dated dismissals, {{tm.forced.cls.unknown}} cannot be timed this way, and minute prices exist only for firms the data vendor still quotes.

Table IA.33 splits the return around each dismissal into windows. They run from the run-up, through the overnight gap and the trading day of the first tradeable day, to the months after. It also reports the release-time classes, the trading rules that use only public release times and the calendar-time alphas.

<!-- TABLE:IA.33 -->

Each trading rule in Panel C uses only releases with a known time, and its Holm p adjusts for the other rules of its group. Shorting at the first open and holding five days comes closest to a gain (above). Panel D's alphas are what an investor acting on the public release could have earned, before costs. The founder columns rest on few firms, so a large return in a single row is weak evidence on its own; the Holm p of each rule says how weak. Panel C leaves out releases without a known time, so no rule is run on the dismissals whose news most likely broke before the filing.

### K. The long-horizon design and further tables

Table IA.41 gives, for stable and all founder firms, what {{invest_usd}} bought at the close of trading day {{d_ann1}} is worth after each horizon. It adds the mean gaps with their tests, the share beating each benchmark, and the median gaps on the dismissals dated to the day. Five years on, {{invest_usd}} in the median stable founder firm is worth {{lh.stable.sp.m60.inv_firm.median}}, and {{invest_usd}} in the S&P 500 over the same windows {{lh.stable.sp.m60.inv_bench.median}}. The distance between those two values is not the stable firms' shortfall. Each is the median of its own column, taken over different firms and dates, while the shortfall of {{lh.stable.sp.m60.gap.median.shortfall_usd}} per {{invest_usd}} invested in Table 1 is the median of each firm's own gap to the S&P 500 over its own five years.

<!-- TABLE:IA.41 -->

Table IA.42 lists the stable founder firms one by one. It shows each firm's size band, what {{invest_usd}} became over three years against the S&P 500 and the three closest competitors, and whether the stock still traded five years on. The outcomes run from bankruptcy to a fourfold gain.

<!-- TABLE:IA.42 -->

The long-horizon design was recorded in a dated document before any of its results for the stable or other founder firms were computed; gaps for all founder firms together at one, three and five years against the S&P 500, the industry average and the competitors, the five-year industry gap among them, had been computed earlier. The document and its hash are available from the author. It fixed the stable rule and its two variants, the groups, the entry day, the four horizons and the four benchmarks. It also fixed the delisting rule, the survival and operating measures, and the families of return tests. It defines the industry average on the S&P {{index_size}} firms of the year before the dismissal; point-in-time membership of the {{sp_midcap}} and the {{sp_smallcap}} is not in the data, so the computation uses the pool of Section 4.1, every firm that appears in the database at any time, which Table IA.45, Panel C checks.

Added after the first results by group: the industry's median firm, the tests of stable against other founder firms, the Holm adjustment across the {{op_family}} operating tests, the bootstrap intervals of the medians and the smallest gaps their tests can pick up, the six-week and prior-year columns of Table 2, the checks of Section 9 on the listing rule and on the clearly forced founders, and the two checks of Table IA.45.

Table IA.44 gives the founder firm against every benchmark around the announcement, the basis of Section 7.

<!-- TABLE:IA.44 -->

Table IA.45 gives the two checks of Section 9 on the benchmarks, at every horizon and for every group. Table IA.43 gives the median gaps at three and five years for every size and index group, the basis of Section 5.2.

<!-- TABLE:IA.45 -->

<!-- TABLE:IA.43 -->

### L. A second coding of the first review's codes

The first review checked {{sc_pop_founder}} founder codes and the reasons of {{sc_pop_reason}} cases, the reasons from the fraud, personal-conduct and conduct reviews. We drew a random fifth: {{sc_n_founder}} founder codes and {{sc_n_reason}} reason codes. Three separate AI models, each started fresh, coded every case from a written code book (in the replication package). Each had the database's notes and source links for the case and was told to turn to the firm's 8-K filing and press coverage where those fell short; some news pages were paywalled or blocked. None was given the first coding, the paper's results or another coder's codes. Founder status was coded yes, no or unclear, and the reason as one of {{reason_codes}} codes. The sample rule uses one distinction among the reasons, fraud or another legal violation against any other (Section 3.1), and Table IA.46 reports it separately.

<!-- TABLE:IA.46 -->

The last column of Table IA.46 compares the first coding with the second coders' majority. The two differ on {{sc_founder_maj_differ}} founder cases, {{sc_reason_maj_differ}} reason cases and {{sc_split_maj_differ}} cases of the sample rule. The codes of every case, the first coding and the three second codings, are in the replication package, so a reader can pick out those cases.

The lowest founder kappa is coder B's, and B's kappa is low against every other coder. Coders A and C agree with each other on founder status at a kappa of {{sc_founder_k_ac}}; B agrees with A at {{sc_founder_k_ab}}, with C at {{sc_founder_k_bc}} and with the first coding at {{sc_founder_k_b}}, where A and C agree with the first coding at {{sc_founder_k_a}} and {{sc_founder_k_c}}.

## References
