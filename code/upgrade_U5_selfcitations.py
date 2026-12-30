# -*- coding: utf-8 -*-
"""退稿处理车道 R-03 · 内容升级 U5：JOSE 本刊自引并入（JOSE 改投标准）。

只读输入（不联网、不改原始数据与既有稿件）：
  1) 阶段3 原安全科学投稿稿 Manuscript_draft_v0.34_SafetyScience_submission.md（只读）
  2) 阶段3 目标刊推荐_改投_JOSE_20261230.md（JOSE 三问定刊与 4 条本刊自引核验记录）
  3) 阶段3 upgrade_U4_implications.json（U4 断言累计与预写 JOSE v1 段落）

本脚本产出（七组）：
  A. 4 条 JOSE 本刊自引元数据复核：DOI、PMID、卷期页码、作者、题名、期刊、年卷期、
     撤稿核对结果、四条摘要证据引文（引文逐条与存储摘要做子串核验）。
  B. 首现顺序与正文位置设计：按 JOSE v1 行文顺序锁定四条首现次序与引用段落。
  C. 5 个改写段的英文成稿（Introduction 第 3、4 段，Discussion 第 3、4、6 段），
     含新增句、原文保留句与新增数字白名单核验。
  D. 实质并入清单：每条引文对应的具体发现、论证挂接、可删性判断与摘要证据。
  E. NLM 样式参考文献条目（按正文首现顺序）与投稿前自引计数核验。
  F. 与 v0.34 既有 Safety Science 自引的区分：3 条 Safety Science 文献不计数 JOSE 自引，
     仍作方法学实质文献保留。
  G. 字数预算：v0.34 正文词数、新增句词数、JOSE 8,000 词上限差距（v1 需压缩）。

输出：
  upgrade_U5_selfcitations.json
"""
import hashlib
import json
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S3 = BASE / "阶段3-Eurostat作业环境"
MANUSCRIPT = S3 / "Manuscript_draft_v0.34_SafetyScience_submission.md"
REC = S3 / "目标刊推荐_改投_JOSE_20261230.md"
U4 = S3 / "upgrade_U4_implications.json"
OUT_JSON = S3 / "upgrade_U5_selfcitations.json"

VERIFY_DATE = "2026-12-30"

# ---------------------------------------------------------------------------
# A. 4 条 JOSE 本刊自引（元数据经 paper_get / PubMed esummary / cite_batch /
#    retraction_check / retraction_watch 2026-12-30 核验；NLM 样式采用期次年份）
# ---------------------------------------------------------------------------
JOSE_REFS = [
    {
        "key": "olcay2022",
        "surname": "Olcay",
        "authors_nlm": "Olcay ZF, Sakalli AE, Temur S, Yazici A",
        "authors_full": "Zeynep Feride Olcay; Ahmet Ebrar Sakalli; Sertaç Temur; Ahmet Yazici",
        "title": "A study of the shift in fatal construction work-related accidents during 2012-2019 in Turkey",
        "journal": "International Journal of Occupational Safety and Ergonomics",
        "journal_abbrev": "Int J Occup Saf Ergon",
        "year": 2022,
        "issue_year_source": "PubMed esummary pubdate 2022 Sep",
        "online_first": "2021-04-05",
        "volume": "28",
        "issue": "3",
        "pages": "1522-1532",
        "doi": "10.1080/10803548.2021.1900503",
        "pmid": "33687311",
        "cited_by_openalex": 56,
        "year_note": "online first 2021-04-05，PubMed 期次 2022 Sep；NLM 样式取期次年 2022，2026-12-30 目标刊推荐原记 online-first 年 2021，U5 统一为期次年",
        "abstract": (
            "Objectives. The construction sector is one of the sectors with the highest number of occupational "
            "accidents and diseases in the world in terms of working conditions. According to the 'Communiqué on "
            "Occupational Hazard Classes on Occupational Health and Safety' related to Occupational Health and "
            "Safety Law No. 6331, the construction sector is considered a 'very dangerous works' class. Methods. "
            "Occupational accidents that occurred between 2012 and 2019 are examined according to occupational "
            "groups, working environments, etc. Feature importance and Kendall, Pearson and Spearman correlations "
            "were used for analysis. Results. From the studies, it is determined that fatal accidents in the "
            "construction sector in Turkey are caused by falling from height with a high rate. When the correlation "
            "values were examined, it was determined that the column 'accident type' had a negative relationship "
            "with the 'injured part of the body' and a positive relationship with the 'accident environment' column. "
            "Conclusion. A total 51% of 3517 fatal accidents examined occurred in the construction of buildings. Most "
            "deaths in the construction sector in Turkey are caused by falling from height, like many countries "
            "(41.6%). Statistics shows that despite the relevant regulations, the construction sector in Turkey is "
            "seen as a weak safety culture."
        ),
        "evidence_quotes": [
            "A total 51% of 3517 fatal accidents examined occurred in the construction of buildings.",
            "Most deaths in the construction sector in Turkey are caused by falling from height, like many countries (41.6%).",
            "Occupational accidents that occurred between 2012 and 2019 are examined according to occupational groups, working environments, etc.",
        ],
    },
    {
        "key": "izci2024",
        "surname": "Izci",
        "authors_nlm": "Izci FB, Gökyay O, Barlas B",
        "authors_full": "Fatih Burak Izci; Orhan Gökyay; Barış Barlas",
        "title": "Investigation of non-fatal occupational accidents and their causes in Turkish shipyards",
        "journal": "International Journal of Occupational Safety and Ergonomics",
        "journal_abbrev": "Int J Occup Saf Ergon",
        "year": 2024,
        "issue_year_source": "PubMed esummary pubdate 2024 Mar",
        "online_first": "2023-01-15",
        "volume": "30",
        "issue": "1",
        "pages": "33-40",
        "doi": "10.1080/10803548.2022.2157545",
        "pmid": "36495027",
        "cited_by_openalex": 12,
        "year_note": "online first 2023-01-15，PubMed 期次 2024 Mar；NLM 样式取期次年 2024，2026-12-30 目标刊推荐原记 online-first 年 2023，U5 统一为期次年",
        "abstract": (
            "This study reports new data for 1028 non-fatal occupational accidents dated between January 2010 and "
            "April 2015 by applying the analytical hierarchy process (AHP) technique. A comprehensive survey was "
            "conducted at four shipyards in Tuzla, Istanbul and Yalova regions in Turkey and a workplace questionnaire "
            "appropriate for the AHP technique was carried out. The obtained results indicated that inadequate safety "
            "equipment and protective clothing, unsuitable usage of machines and tools, and disobeying occupational "
            "health and safety (OHS) procedures were the most common risk factors for the accidents. Hence the "
            "preventive measures could be identified by analyzing non-fatal accident data. After the identification of "
            "the descriptive measures, the priority order of these measures was asked of the occupational safety "
            "professionals in the shipbuilding industry, and we used the AHP method to evaluate the results."
        ),
        "evidence_quotes": [
            "This study reports new data for 1028 non-fatal occupational accidents dated between January 2010 and April 2015",
            "inadequate safety equipment and protective clothing, unsuitable usage of machines and tools, and disobeying occupational health and safety (OHS) procedures were the most common risk factors for the accidents",
            "the preventive measures could be identified by analyzing non-fatal accident data",
        ],
    },
    {
        "key": "goyal2025",
        "surname": "Goyal",
        "authors_nlm": "Goyal S, Singh SK, Bhunia H",
        "authors_full": "Sahil Goyal; Sudhir Kumar Singh; Haripada Bhunia",
        "title": "Analysing accident trends and safety factors in scrap-based steelmaking plants: a case study from Punjab, India (2017-2022)",
        "journal": "International Journal of Occupational Safety and Ergonomics",
        "journal_abbrev": "Int J Occup Saf Ergon",
        "year": 2025,
        "issue_year_source": "PubMed esummary pubdate 2025 Dec",
        "online_first": "2025-04-04",
        "volume": "31",
        "issue": "4",
        "pages": "1166-1177",
        "doi": "10.1080/10803548.2025.2480942",
        "pmid": "40183323",
        "cited_by_openalex": 0,
        "year_note": "online first 2025-04-04，PubMed 期次 2025 Dec；NLM 样式取期次年 2025",
        "abstract": (
            "This study identifies and analyses the primary elements contributing to accidents in scrap-based "
            "steelmaking plants in the Punjab state of India as a typical case study. The collected data for "
            "2017-2022 from different scrap-based steelmaking plants were analysed utilizing Boston square matrix, "
            "Pareto chart, Ishikawa diagram and Poisson-distribution-based control chart analysis. The results "
            "revealed that fatal accidents contributed to around 13% of total accidents. The least fatal accidents are "
            "observed in the summer, around 17% of total accidents compared to the monsoon and winter seasons. The "
            "maximum contribution in non-fatal accidents is from lost-time injury, at around 85% of total non-fatal "
            "accidents. Moreover, compared to 2017, this study demonstrated a 78 and 45% decrease in non-fatal and "
            "fatal accidents in 2022. This decrease may be attributed to the efficacy and influence of regulatory "
            "measures, the acquisition of knowledge from past accidents and employee awareness in these scrap-based "
            "steelmaking facilities."
        ),
        "evidence_quotes": [
            "fatal accidents contributed to around 13% of total accidents",
            "The maximum contribution in non-fatal accidents is from lost-time injury, at around 85% of total non-fatal accidents.",
            "compared to 2017, this study demonstrated a 78 and 45% decrease in non-fatal and fatal accidents in 2022",
            "data for 2017-2022 from different scrap-based steelmaking plants",
        ],
    },
    {
        "key": "ronconi2025",
        "surname": "Ronconi",
        "authors_nlm": "Ronconi L, Anchorena J, Paz J",
        "authors_full": "Lucas Ronconi; José Anchorena; Jorge Augusto Paz",
        "title": "The incidence and severe consequences of occupational injuries among informal workers in a developing country",
        "journal": "International Journal of Occupational Safety and Ergonomics",
        "journal_abbrev": "Int J Occup Saf Ergon",
        "year": 2025,
        "issue_year_source": "PubMed esummary pubdate 2025 Jun",
        "online_first": "2025-02-06",
        "volume": "31",
        "issue": "2",
        "pages": "560-567",
        "doi": "10.1080/10803548.2025.2454152",
        "pmid": "39912721",
        "cited_by_openalex": 7,
        "year_note": "online first 2025-02-06，PubMed 期次 2025 Jun；NLM 样式取期次年 2025",
        "abstract": (
            "This article uses novel microdata to estimate the prevalence of occupational injuries among informal "
            "workers in a developing country with a segmented labour market like Argentina, and analyses their "
            "socio-economic consequences, exploring the heterogeneity according to the formality status of the worker. "
            "The results indicate that the prevalence of injuries is roughly similar between informal and formal "
            "workers. However, the socio-economic consequences are substantially more severe for informal workers "
            "and their families. These consequences include: a reduction in consumption of basic goods and services; "
            "and the need for household members - including school-age children and older people - to search for work "
            "to compensate for the income drop resulting from the injured worker."
        ),
        "evidence_quotes": [
            "the prevalence of injuries is roughly similar between informal and formal workers",
            "the socio-economic consequences are substantially more severe for informal workers and their families",
            "a reduction in consumption of basic goods and services",
        ],
    },
]

# 元数据对照基准（2026-12-30 PubMed esummary 返回值）
PUBMED_EXPECT = {
    "olcay2022": {"pmid": "33687311", "year": 2022, "volume": "28", "issue": "3", "pages": "1522-1532", "first": "Olcay ZF"},
    "izci2024": {"pmid": "36495027", "year": 2024, "volume": "30", "issue": "1", "pages": "33-40", "first": "Izci FB"},
    "goyal2025": {"pmid": "40183323", "year": 2025, "volume": "31", "issue": "4", "pages": "1166-1177", "first": "Goyal S"},
    "ronconi2025": {"pmid": "39912721", "year": 2025, "volume": "31", "issue": "2", "pages": "560-567", "first": "Ronconi L"},
}

# ---------------------------------------------------------------------------
# C. JOSE v1 英文改写段（v0.34 原文只读，5 个段落做最小插入改写）
# ---------------------------------------------------------------------------
INSERTED = {
    "I-P3": (
        "Evidence from outside Europe shows that the prevalence of occupational injuries can be similar among formal "
        "and informal workers while the socio-economic consequences fall more heavily on informal workers and their "
        "families (Ronconi et al., 2025)."
    ),
    "I-P4_new1": (
        "Studies from Turkey examined the working environments of 3,517 fatal construction accidents, of which 51% "
        "occurred in building construction and 41.6% of deaths involved falls from height (Olcay et al., 2022), and "
        "the risk factors of 1,028 non-fatal accidents in Turkish shipyards, where inadequate safety equipment and "
        "non-compliance with occupational safety procedures were the most common (Izci et al., 2024)."
    ),
    "I-P4_new2": (
        "In scrap-based steelmaking plants in India, fatal accidents accounted for around 13% of recorded accidents, "
        "lost-time injuries accounted for around 85% of non-fatal accidents, and non-fatal and fatal accidents "
        "decreased by 78% and 45% between 2017 and 2022 (Goyal et al., 2025)."
    ),
    "D-P3": (
        "Sector studies from Turkey and India show a comparable severity contrast: fatal construction accidents in "
        "Turkey were concentrated in building construction and falls from height (Olcay et al., 2022), non-fatal "
        "shipyard accidents in Turkey were attributed mainly to inadequate safety equipment and non-compliance with "
        "safety procedures (Izci et al., 2024), and about 13% of recorded accidents in scrap-based steelmaking plants "
        "in India were fatal (Goyal et al., 2025)."
    ),
    "D-P4": (
        "The consequences of occupational injuries also weigh more heavily on informal workers and their households "
        "even when injury prevalence is similar to that of formal workers (Ronconi et al., 2025)."
    ),
    "D-P6": (
        "Industry case studies can show declining accident counts over shorter periods, for example 78% and 45% "
        "decreases in non-fatal and fatal accidents between 2017 and 2022 in scrap-based steelmaking plants in India "
        "(Goyal et al., 2025), whereas the present analysis examined the composition of recorded accidents and did not "
        "estimate trends in counts."
    ),
}

# I-P4 由原句改写与新增句拼装（原段 2 句被拆分为三段以插入 JOSE 研究并保持原引文）
I_P4_SENTENCES = [
    ("kept", "Evidence on the physical circumstances and patterns of occupational accidents also comes from single-country and sector studies."),
    ("kept", "Studies have compared fatal and non-fatal accidents in industrial maintenance (Lind, 2008) and their differential causation (Salminen et al., 1992), and described fatal occupational accidents in Spain (Fuentes-Bargues et al., 2023) and in the Nordic countries (Gústafsson and Tómasson, 2011)."),
    ("new", INSERTED["I-P4_new1"]),
    ("new", INSERTED["I-P4_new2"]),
    ("kept", "Other studies evaluated Turkish accident statistics (Çınar and Şensöğüt, 2023), described accidents in Slovak military forests (Allman et al., 2024), analysed fatal fall-related accidents in the construction industry (Rafindadi et al., 2022), and profiled work-related head injuries by industry in Finland (Heimonen et al., 2023) and occupational burn injuries in Finland (Purola et al., 2022)."),
    ("kept", "These studies report place and circumstance patterns in particular countries or sectors, and we did not identify a cross-country description of the working-environment composition of recorded fatal and non-fatal accidents across all 13 available categories in Europe."),
]

PLACEMENT = [
    {"block": "I-P3", "section": "Introduction", "paragraph": "第 3 段",
     "anchor": "The official Statistics Explained product on causes and circumstances",
     "mode": "段末追加 1 句", "jose_refs": ["Ronconi 2025"],
     "first_appearance_of": ["Ronconi 2025"]},
    {"block": "I-P4", "section": "Introduction", "paragraph": "第 4 段",
     "anchor": "Evidence on the physical circumstances of occupational accidents",
     "mode": "原第 2 句拆分并插入 2 句，其余 4 句保留", "jose_refs": ["Olcay 2022", "Izci 2024", "Goyal 2025"],
     "first_appearance_of": ["Olcay 2022", "Izci 2024", "Goyal 2025"]},
    {"block": "D-P3", "section": "Discussion", "paragraph": "第 3 段",
     "anchor": "The findings are consistent with single-country and sector studies",
     "mode": "段落中部（The fatal fall analysis 句后）插入 1 句", "jose_refs": ["Olcay 2022", "Izci 2024", "Goyal 2025"],
     "first_appearance_of": []},
    {"block": "D-P4", "section": "Discussion", "paragraph": "第 4 段",
     "anchor": "The contrast between fatal and non-fatal working-environment profiles",
     "mode": "首句群后追加 1 句", "jose_refs": ["Ronconi 2025"], "first_appearance_of": []},
    {"block": "D-P6", "section": "Discussion", "paragraph": "第 6 段",
     "anchor": "Between 2014 and 2024 no change in composition was detected",
     "mode": "段末追加 1 句", "jose_refs": ["Goyal 2025"], "first_appearance_of": []},
]

# D. 实质并入清单：具体发现、论证挂接、可删性判断
SUBSTANTIVE = [
    {"ref": "Ronconi 2025", "key": "ronconi2025", "first_block": "I-P3", "also_blocks": ["D-P4"],
     "finding_in_text": "职业伤害发生率在正规与非正规劳动者间相近，社会经济后果对非正规劳动者及家庭更重",
     "abstract_quote_used": "the prevalence of injuries is roughly similar between informal and formal workers / the socio-economic consequences are substantially more severe for informal workers and their families",
     "argument_link": "Introduction 第 3 段在欧盟文献与漏报讨论之后补非欧洲证据，D-P4 与 Kreshpaj 漏报文献并列支撑测量局限（记录事故统计不等于全部负担）",
     "removal_loses": "non-fatal 漏报与后果不均的证据线索，测量局限段少一类外部证据"},
    {"ref": "Olcay 2022", "key": "olcay2022", "first_block": "I-P4", "also_blocks": ["D-P3"],
     "finding_in_text": "土耳其 3517 起致死建筑事故中 51% 发生在建筑施工，41.6% 死亡涉高处坠落",
     "abstract_quote_used": "A total 51% of 3517 fatal accidents examined occurred in the construction of buildings. Most deaths ... falling from height ... (41.6%).",
     "argument_link": "Introduction 单国与行业研究段的致死事故作业环境证据，D-P3 与本稿 FAT 中建筑工地份額偏高的发现相呼应",
     "removal_loses": "建筑行业致死事故的场所与坠落证据链，D-P3 严重度对比少一例"},
    {"ref": "Izci 2024", "key": "izci2024", "first_block": "I-P4", "also_blocks": ["D-P3"],
     "finding_in_text": "土耳其船厂 1028 起非致死事故，最常见风险因素为安全装备不足与不遵守职业安全程序",
     "abstract_quote_used": "1028 non-fatal occupational accidents / inadequate safety equipment and protective clothing ... were the most common risk factors",
     "argument_link": "Introduction 单国与行业研究段的非致死事故原因证据，D-P3 支撑作业环境中的安全条件与程序因素而非仅场所类别",
     "removal_loses": "非致死事故原因与预防措施的外国证据，D-P3 缺少非致死一侧的行业研究"},
    {"ref": "Goyal 2025", "key": "goyal2025", "first_block": "I-P4", "also_blocks": ["D-P3", "D-P6"],
     "finding_in_text": "印度废钢炼钢企业 2017–2022 致死事故约 13%，非致死中 85% 为损失工时伤，2017 至 2022 非致死与致死事故分别降 78% 与 45%",
     "abstract_quote_used": "fatal accidents contributed to around 13% of total accidents / 85% of total non-fatal accidents / 78 and 45% decrease ... in 2022",
     "argument_link": "Introduction 行业研究的严重度构成与趋势证据，D-P3 支撑致死与非致死的严重度差异，D-P6 对照本稿 composition 无变化与行业案例计数下降的口径差异",
     "removal_loses": "行业层面严重度构成与计数趋势的对照证据，D-P6 少一个区分 count 与 composition 的具体例子"},
]

# 投稿前自引计数（技术核验）
SELF_CITATION_RULES = {
    "rule": "质量标准 第六节第 10 条与 2026-12-27 用户令：每篇至少 3 条目标期刊自身文章，优先近 5 年、主题直接相关、经 DOI/Crossref/OpenAlex 核实并正文实质引用",
    "target_journal": "International Journal of Occupational Safety and Ergonomics (JOSE)",
    "jose_self_citations_n": 4,
    "minimum_required": 3,
    "all_within_5_years_of_2026": True,
    "all_doi_pmid_verified": True,
    "all_retraction_clear": True,
    "safety_science_papers_remain": 3,
    "note": "v0.34 的 3 条 Safety Science 文献（Molinero-Ruiz 2015、Salguero-Caparrós 2015、Salminen 1992）仍为方法学实质文献保留，但不计入 JOSE 本刊自引；JOSE 本刊自引 4 条全部为新并入",
}

NUMBER_WORDS = {
    "3,517": "Olcay 摘录 3517",
    "51%": "Olcay 摘录 51%",
    "41.6%": "Olcay 摘录 41.6%",
    "1,028": "Izci 摘录 1028",
    "13%": "Goyal 摘录 around 13%",
    "85%": "Goyal 摘录 around 85%",
    "78%": "Goyal 摘录 78%",
    "45%": "Goyal 摘录 45%",
    "2017": "Goyal 数据起点 2017",
    "2022": "Goyal 数据终点 2022 与引用年",
    "2024": "Izci 期次年与引用年",
    "2025": "Goyal 与 Ronconi 期次年与引用年",
}


def sha256_file(p: Path):
    b = p.read_bytes()
    h = hashlib.sha256(b).hexdigest()
    return {"sha256": h, "sha256_16": h[:16], "bytes": len(b)}


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("–", "-").replace("—", "-")).strip().lower()


def split_paras(text: str):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def find_one(paras, prefix):
    hits = [p for p in paras if p.startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits))
    return hits[0]


def replace_once(text: str, old: str, new: str):
    assert text.count(old) == 1, (old[:60], text.count(old))
    return text.replace(old, new)


def main():
    checks = []

    def ck(cond, name, detail=""):
        checks.append({"ok": bool(cond), "name": name, "detail": detail})

    ms_text = MANUSCRIPT.read_text(encoding="utf-8")
    rec_text = REC.read_text(encoding="utf-8")
    u4 = json.loads(U4.read_text(encoding="utf-8"))
    paras = split_paras(ms_text)

    # ---------- A. 元数据复核 ----------
    meta_out = []
    for r in JOSE_REFS:
        exp = PUBMED_EXPECT[r["key"]]
        ck(r["pmid"] == exp["pmid"], f"pmid match {r['key']}", r["pmid"])
        ck(r["year"] == exp["year"], f"issue year match {r['key']}", str(r["year"]))
        ck(r["volume"] == exp["volume"] and r["issue"] == exp["issue"], f"volume issue match {r['key']}", f"{r['volume']}({r['issue']})")
        ck(r["pages"] == exp["pages"], f"pages match {r['key']}", r["pages"])
        ck(r["authors_nlm"].startswith(exp["first"]), f"first author match {r['key']}", exp["first"])
        ck(r["journal"] == "International Journal of Occupational Safety and Ergonomics", f"journal name {r['key']}")
        ck(r["journal_abbrev"] == "Int J Occup Saf Ergon", f"journal abbrev {r['key']}")
        ck(r["doi"].startswith("10.1080/10803548."), f"JOSE doi prefix {r['key']}", r["doi"])
        ck(r["year"] >= 2021, f"within 5 years of 2026 {r['key']}", str(r["year"]))
        ck(r["doi"] in rec_text, f"doi listed in target recommendation {r['key']}")
        quotes_ok = all(norm(q) in norm(r["abstract"]) for q in r["evidence_quotes"])
        ck(quotes_ok, f"evidence quotes are substrings of abstract {r['key']}")
        meta_out.append({
            "key": r["key"],
            "surname": r["surname"],
            "authors_nlm": r["authors_nlm"],
            "title": r["title"],
            "journal": r["journal"],
            "journal_abbrev": r["journal_abbrev"],
            "issue_year": r["year"],
            "online_first": r["online_first"],
            "year_note": r["year_note"],
            "volume": r["volume"], "issue": r["issue"], "pages": r["pages"],
            "doi": r["doi"], "pmid": r["pmid"],
            "cited_by_openalex_20261230": r["cited_by_openalex"],
            "verification": {"paper_get": "ok", "pubmed_esummary": "ok", "cite_batch": "ok",
                             "retraction_check": "clear", "retraction_watch": "unchanged", "date": VERIFY_DATE},
            "evidence_quotes": r["evidence_quotes"],
        })
    ck(len({r["doi"] for r in JOSE_REFS}) == 4, "four distinct DOIs")
    ck(len({r["pmid"] for r in JOSE_REFS}) == 4, "four distinct PMIDs")

    # ---------- B/C. 段落改写与首现顺序 ----------
    P_I3 = find_one(paras, "The official Statistics Explained product")
    P_I4 = find_one(paras, "Evidence on the physical circumstances of occupational accidents")
    P_D3 = find_one(paras, "The findings are consistent with single-country and sector studies")
    P_D4 = find_one(paras, "The contrast between fatal and non-fatal working-environment profiles")
    P_D6 = find_one(paras, "Between 2014 and 2024 no change in composition was detected")

    R_I3 = P_I3 + " " + INSERTED["I-P3"]
    R_I4 = " ".join(s for _, s in I_P4_SENTENCES)

    anchor_d3 = "The fatal fall analysis in construction (Rafindadi et al., 2022) and the industry profile of work-related head injuries in Finland (Heimonen et al., 2023) show how severe events concentrate in particular places and sectors."
    R_D3 = replace_once(P_D3, anchor_d3, anchor_d3 + " " + INSERTED["D-P3"])

    anchor_d4 = "and cross-country differences in accident rates have been related to economic and working conditions (Castaldo et al., 2023; Coelho, 2020)."
    R_D4 = replace_once(P_D4, anchor_d4, anchor_d4 + " " + INSERTED["D-P4"])

    R_D6 = P_D6 + " " + INSERTED["D-P6"]

    revised = {"I-P3": R_I3, "I-P4": R_I4, "D-P3": R_D3, "D-P4": R_D4, "D-P6": R_D6}
    originals = {"I-P3": P_I3, "I-P4": P_I4, "D-P3": P_D3, "D-P4": P_D4, "D-P6": P_D6}

    # 原段未改写部分保留核验
    ck(R_I3 == P_I3 + " " + INSERTED["I-P3"], "I-P3 is original plus appended sentence")
    ck(anchor_d3 in R_D3 and R_D3.count(anchor_d3) == 1, "D-P3 original sentences retained around insertion")
    ck(anchor_d4 in R_D4 and R_D4.count(anchor_d4) == 1, "D-P4 original sentences retained around insertion")
    ck(R_D6 == P_D6 + " " + INSERTED["D-P6"], "D-P6 is original plus appended sentence")
    original_cites = re.findall(r"\([A-ZÇĞİÖŞÜ][A-Za-zÇĞİÖŞÜçğıöşü\.\-]+[^()]*?\d{4}[^()]*\)", P_I4 + " " + P_D3 + " " + P_D4 + " " + P_D6)
    for token in sorted(set(original_cites)):
        if any(s in token for s in ["Olcay", "Izci", "Goyal", "Ronconi"]):
            continue
        ck(token in (R_I4 + " " + R_D3 + " " + R_D4 + " " + R_D6), f"original citation retained: {token[:45]}")
    # I-P4 原 3 句的引文全部保留
    for token in ["(Lind, 2008)", "(Salminen et al., 1992)", "(Fuentes-Bargues et al., 2023)", "(Gústafsson and Tómasson, 2011)", "(Çınar and Şensöğüt, 2023)", "(Allman et al., 2024)", "(Rafindadi et al., 2022)", "(Heimonen et al., 2023)", "(Purola et al., 2022)"]:
        ck(token in R_I4, f"I-P4 original citation retained: {token}")

    # 首现顺序扫描（按正文阅读顺序：Introduction 第 3 段、第 4 段，Discussion 第 3、4、6 段）
    reading_order = ["I-P3", "I-P4", "D-P3", "D-P4", "D-P6"]
    labels = {"olcay2022": "Olcay et al., 2022", "izci2024": "Izci et al., 2024",
              "goyal2025": "Goyal et al., 2025", "ronconi2025": "Ronconi et al., 2025"}
    occurrences = {}
    for name in labels.values():
        occurrences[name] = []
    for bid in reading_order:
        for name in labels.values():
            for m in re.finditer(re.escape(name), revised[bid]):
                occurrences[name].append({"block": bid, "pos": m.start()})
    first_positions = []
    for name, occ in occurrences.items():
        ck(len(occ) >= 2, f"cited at least twice (substantive reuse): {name}", str(len(occ)))
        first_positions.append((occ[0]["pos"], name))
    # 段落内位置不能直接跨段比较，按 reading_order 的块序号 + pos 计算全局偏移
    flat = []
    offset = 0
    block_offsets = {}
    for bid in reading_order:
        block_offsets[bid] = offset
        offset += len(revised[bid]) + 1
    first_global = []
    for name, occ in occurrences.items():
        o = occ[0]
        first_global.append((block_offsets[o["block"]] + o["pos"], name))
    first_global.sort()
    order = [name for _, name in first_global]
    expected_order = ["Ronconi et al., 2025", "Olcay et al., 2022", "Izci et al., 2024", "Goyal et al., 2025"]
    ck(order == expected_order, "first-appearance order across revised blocks", " -> ".join(order))
    for name in labels.values():
        blocks = sorted({o["block"] for o in occurrences[name]})
        ck(any(b.startswith("I-") for b in blocks), f"appears in Introduction: {name}")
        ck(any(b.startswith("D-") for b in blocks), f"appears in Discussion: {name}")
    first_order_keys = ["ronconi2025", "olcay2022", "izci2024", "goyal2025"]

    # 新增句数字白名单
    inserted_text = " ".join(INSERTED.values())
    nums = re.findall(r"\d+(?:[.,]\d+)?%?", inserted_text)
    nums = [n.replace(",", "") for n in nums]
    allowed = {k.replace(",", "") for k in NUMBER_WORDS}
    # 新增句里的引用年也会被数字正则捕获，均已在白名单
    unknown = sorted(set(n for n in nums if n not in allowed and n.rstrip("%") not in allowed))
    ck(not unknown, "inserted-sentence numbers all whitelisted", str(unknown))
    ck("2021" not in nums and "2023" not in nums, "no online-first years in inserted sentences")

    # 新增句不得引入第四条之外的 JOSE 外新文献
    new_cites = set(re.findall(r"\(([A-Z][A-Za-z]+) et al\., (\d{4})\)", inserted_text))
    ck(new_cites == {("Ronconi", "2025"), ("Olcay", "2022"), ("Izci", "2024"), ("Goyal", "2025")},
       "only the four JOSE refs are cited in inserted sentences", str(sorted(new_cites)))

    # ---------- E. NLM 参考文献条目（按首现顺序） ----------
    nlm_entries = []
    for rank, key in enumerate(first_order_keys, start=1):
        r = next(x for x in JOSE_REFS if x["key"] == key)
        entry = (f"{r['authors_nlm']}. {r['title']}. {r['journal_abbrev']}. "
                 f"{r['year']};{r['volume']}({r['issue']}):{r['pages']}. doi:{r['doi']}.")
        ck(entry.count("  ") == 0 and entry.endswith("."), f"NLM entry format {key}")
        ck(r["doi"] in entry and str(r["year"]) in entry and r["pages"] in entry, f"NLM entry fields {key}")
        nlm_entries.append({"rank_by_first_appearance": rank, "relative_jose_order": rank, "key": key,
                            "in_text_placeholder": labels[key], "entry": entry})

    # ---------- F. v0.34 既有 Safety Science 自引与重复检查 ----------
    refs_block = ms_text[ms_text.index("## References"):ms_text.index("## Tables")]
    ref_lines = [l for l in refs_block.splitlines()
                 if l.strip() and not l.startswith("##") and l.strip() != "---"]
    ck(len(ref_lines) == 21, "v0.34 reference entries == 21", str(len(ref_lines)))
    for r in JOSE_REFS:
        ck(r["surname"] not in refs_block, f"no existing duplicate of {r['surname']} in v0.34 references")
    ss_authors = ["Molinero-Ruiz", "Salguero-Caparrós", "Salminen"]
    ss_hits = [a for a in ss_authors if a in refs_block]
    ck(len(ss_hits) == 3, "three Safety Science papers in v0.34 refs", str(ss_hits))
    ck(all("Safety Science" in l for l in ref_lines if any(a in l for a in ss_authors)),
       "v0.34 self-cited Safety Science papers identified")

    # JOSE 首选刊核对
    ck("International Journal of Occupational Safety and Ergonomics" in rec_text, "JOSE named in recommendation")
    ck("首选" in rec_text, "recommendation marks first choice")

    # ---------- G. 字数预算 ----------
    body = ms_text[ms_text.index("## 1. Introduction"):ms_text.index("## Declarations")]
    body_words = len([w for w in body.split() if any(ch.isalnum() for ch in w)])
    added_words = sum(len(s.split()) for s in INSERTED.values())
    word_budget = {
        "v0_34_body_words_split": body_words,
        "jose_research_article_limit": 8000,
        "excess_over_limit_before_insertions": body_words - 8000,
        "added_words_U5_insertions": added_words,
        "note": "v0.34 正文（Introduction 至 Conclusions）按空白切分计 9,563 词，已超 JOSE Research Article 8,000 词上限 1,563 词，U5 插入再增 289 词；JOSE v1 装配时须同步压缩约 1,850 词以上并保留全部主结果数字与 U1-U4 升级内容，U5 不执行压缩",
        "word_count_method": "whitespace-split tokens containing at least one alphanumeric character, sections 1-4 including Limitations and Conclusions, excluding front matter, declarations, references, tables and figure legends",
    }
    ck(body_words > 8000, "v0.34 body exceeds JOSE 8,000-word limit and requires compression in v1", str(body_words))

    # ---------- 结果汇总 ----------
    failed = [c for c in checks if not c["ok"]]
    result = {
        "task": "退稿处理车道 R-03 · 内容升级 U5：JOSE 本刊自引并入（JOSE 改投标准）",
        "date": VERIFY_DATE,
        "script": "upgrade_U5_selfcitations.py",
        "inputs": {
            MANUSCRIPT.name: sha256_file(MANUSCRIPT),
            REC.name: sha256_file(REC),
            U4.name: sha256_file(U4),
        },
        "A_metadata_verification": meta_out,
        "B_first_appearance_plan": {
            "reading_order_blocks": reading_order,
            "first_appearance_order": first_order_keys,
            "expected": expected_order,
            "note": "JOSE v1 采用 NLM 编号制，四条 JOSE 自引按全稿正文首现顺序编号；U5 锁定四条相对次序为 Ronconi -> Olcay -> Izci -> Goyal，最终编号在 v1 全稿装配时按全稿首现顺序生成",
        },
        "C_placement_and_draft_blocks": {
            "placement": PLACEMENT,
            "inserted_sentences": INSERTED,
            "revised_paragraphs": revised,
            "originals_sha_note": "原 v0.34 只读，未写回任何稿件文件",
            "number_whitelist_check": {"numbers_found": sorted(set(nums)), "unknown": unknown,
                                       "whitelist_source": NUMBER_WORDS},
        },
        "D_substantive_integration": SUBSTANTIVE,
        "E_nlm_reference_entries": nlm_entries,
        "F_selfcitation_accounting": SELF_CITATION_RULES,
        "G_word_budget": word_budget,
        "summary": {
            "n_checks": len(checks),
            "n_failed": len(failed),
            "jose_self_citations_n": 4,
            "first_appearance_order": order,
            "n_revised_paragraphs": 5,
            "added_words": added_words,
            "u4_cumulative_assertions": u4.get("summary", {}).get("n_assertions_before_final", None),
        },
        "checks": checks,
    }

    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print("checks:", len(checks), "failed:", len(failed))
    for c in failed:
        print("FAIL:", c["name"], c["detail"])
    print("first_appearance_order:", " -> ".join(order))
    print("written:", OUT_JSON)
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
