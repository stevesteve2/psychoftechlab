#!/usr/bin/env python3
"""Assemble the Psychology of Technology Lab static site from templates + page bodies.
Run: python3 build_site.py   (re-run any time you edit a body below)"""
import pathlib

ROOT = pathlib.Path(__file__).parent
HEAD = (ROOT / "_head.tmpl").read_text()
# version the stylesheet link so browsers never show a page with an out-of-date cached style.css
import hashlib
HEAD = HEAD.replace('href="style.css"', 'href="style.css?v=' + hashlib.md5((ROOT / "style.css").read_bytes()).hexdigest()[:8] + '"')
NAV = (ROOT / "_nav.tmpl").read_text()
FOOT = (ROOT / "_foot.tmpl").read_text()

SITE = "https://psychoftechlab.com/"

# reading order: each page ends with a band leading to the next one
ORDER = [("index.html", "Home"), ("publications.html", "Publications"), ("grants.html", "Grants & Projects"), ("people.html", "People"),
         ("inside.html", "Inside the Lab"), ("media.html", "Media"), ("join.html", "Work With Us")]
def next_band(fname):
    names = [f for f, _ in ORDER]
    if fname not in names or fname == names[-1]: return ""
    nf, nt = ORDER[names.index(fname) + 1]
    return f'''<a class="next-page" href="{nf}"><div class="wrap"><span>Next</span><b>{nt.replace("&", "&amp;")}</b><i aria-hidden="true">↓</i></div></a>
'''

def page(fname, title, desc, body, extra_script=""):
    nav = NAV if fname == "index.html" else NAV.replace(f'href="{fname}"', f'href="{fname}" class="active keep"')
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Psychology of Technology Lab">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{'' if fname == 'index.html' else fname}">
<meta property="og:image" content="{SITE}images/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="favicon.svg?v=2">
<link rel="alternate icon" type="image/png" href="favicon.png?v=2">
<link rel="apple-touch-icon" href="favicon.png?v=2">
{HEAD}</head>
<body>
{nav}
{body}
{FOOT}{extra_script}
</body>
</html>"""
    (ROOT / fname).write_text(html)
    print("wrote", fname)

from index_page import INDEX_BODY, INDEX_SCRIPT
from kp_cards import KP_GRID, KP_TAP_JS

# ---------------------------------------------------------------- publications
def pub(venue, title, url, authors):
    link = f'<a href="{url}" target="_blank" rel="noopener">{title}</a>' if url else title
    return f'''<div class="pub"><div class="venue">{venue}</div>
      <div><div class="title">{link}</div>
      <div class="authors">{authors}</div></div></div>'''

SOCIAL = "".join([
 pub("Nature · RR", "Testing the causal impact of social media reduction around the globe",
     "https://osf.io/preprints/psyarxiv/ujtxa_v1",
     "Rathje*, Asimovic*, Ventura*, Karsting, Mughal, Robertson, Barrie, The Global Social Media Experiment Team, Tucker &amp; Van Bavel — Registered Report, In-Principle Acceptance at Nature"),
 pub("TiCS · 2025", "The psychology of virality", "https://doi.org/10.1016/j.tics.2025.06.014",
     "Rathje &amp; Van Bavel — Trends in Cognitive Sciences"),
 pub("Preprint", "Unfollowing partisan accounts reduces out-party animosity and increases social media satisfaction",
     "https://doi.org/10.31234/osf.io/acbwg",
     "Rathje, He, Harjani, Roozenbeek, Pretus, Gray, van der Linden &amp; Van Bavel — invited revision at Nature Communications"),
 pub("Sci Rep · 2026", "Social comparison and maladaptive emotion regulation are associated with poorer mental health in social media users", "",
     "Castillo-Gualda, Rathje &amp; Ramos-Cejudo — Scientific Reports"),
 pub("PNAS Nexus · 2025", "Estimating the effect size of moral contagion in online networks: A pre-registered replication and meta-analysis",
     "https://doi.org/10.1093/pnasnexus/pgaf327",
     "Brady, Rathje, Globig &amp; Van Bavel — PNAS Nexus"),
 pub("Nature · 2024", "To tackle social-media harms, mandate data access for researchers",
     "https://doi.org/10.1038/d41586-024-02853-0", "Rathje — Nature (Correspondence)"),
 pub("PPS · 2023", "People think that social media platforms do (but should not) amplify divisive content",
     "https://doi.org/10.1177/17456916231190392",
     "Rathje, Robertson, Brady &amp; Van Bavel — Perspectives on Psychological Science"),
 pub("NHB · 2023", "Accuracy and social motivations shape belief in (mis)information",
     "https://doi.org/10.1038/s41562-023-01540-w",
     "Rathje, Roozenbeek, Van Bavel &amp; van der Linden — Nature Human Behaviour"),
 pub("PNAS Nexus · 2022", "Social media behavior is associated with vaccine hesitancy",
     "https://doi.org/10.1093/pnasnexus/pgac207",
     "Rathje, He, Roozenbeek, Van Bavel &amp; van der Linden — PNAS Nexus"),
 pub("Sci Adv · 2022", "Psychological inoculation improves resilience against misinformation on social media",
     "https://doi.org/10.1126/sciadv.abo6254",
     "Roozenbeek, van der Linden, Goldberg, Rathje &amp; Lewandowsky — Science Advances"),
 pub("PNAS · 2021", "Out-group animosity drives engagement on social media",
     "https://doi.org/10.1073/pnas.2024292118",
     "Rathje, Van Bavel &amp; van der Linden — Proceedings of the National Academy of Sciences"),
 pub("TiCS · 2021", "How social media shapes polarization", "https://doi.org/10.1016/j.tics.2021.07.013",
     "Van Bavel, Rathje, Harris, Robertson &amp; Sternisko — Trends in Cognitive Sciences"),
])

AI = "".join([
 pub("Preprint", "The Impact of Sycophantic AI on Attitudes and Decisions",
     "https://osf.io/preprints/psyarxiv/vmyek_v1",
     "Rathje, Ye, Globig, Pillai, Oldemburgo de Mello, Chen &amp; Van Bavel — invited revision at Nature Human Behaviour"),
 pub("Preprint", "Individual-level interventions against sycophantic AI reduce its appeal but not its persuasiveness",
     "https://arxiv.org/abs/2607.25166",
     "Ye, Kraut &amp; Rathje — under revision at FAccT"),
 pub("Preprint", "What counts as AI sycophancy? A taxonomy and expert survey of a fragmented construct",
     "https://arxiv.org/abs/2605.21778",
     "Ye, Ibrahim, Bo, Cheng, Mattsson, Vennemeyer, Kraut &amp; Rathje — under revision at FAccT"),
 pub("Preprint", "AI writing on social media is associated with greater engagement and productivity",
     "https://arxiv.org/abs/2611.35492",
     "Wu, Ng, Ye, Zhang, He, Wallis &amp; Rathje — preprint"),
 pub("Nature · 2026", "Artificial intelligence and the future of public opinion research", "",
     "Hillygus, Rothschild, Clinton, Barari, Buskirk, Kreuter, Marlar, Rathje &amp; Shaw — Nature"),
 pub("CHB · 2026", "Perceived (mis)alignment in generative artificial intelligence varies across countries", "https://doi.org/10.1016/j.chb.2026.109270",
     "Globig, Xu, Rathje &amp; Van Bavel — Computers in Human Behavior"),
 pub("NHB · 2026", "A reporting checklist for LLMs in behavioural science", "",
     "Feuerriegel, Barrie, Crockett, Globig, McLoughlin, Mirea, Spirling, Yang, … Rathje &amp; Ribeiro — Nature Human Behaviour"),
 pub("Nat Comp Sci · 2025", "Generative language models exhibit social identity biases",
     "https://arxiv.org/abs/2310.15819",
     "Hu, Kyrychenko, Rathje, Collier, van der Linden &amp; Roozenbeek — Nature Computational Science"),
 pub("PNAS · 2024", "GPT is an effective tool for multilingual psychological text analysis",
     "https://doi.org/10.1073/pnas.2308950121",
     "Rathje*, Mirea*, Sucholutsky, Marjieh, Robertson &amp; Van Bavel — Proceedings of the National Academy of Sciences"),
 pub("BJP · 2024", "Artificial intelligence chatbots mimic human collective behaviour",
     "https://doi.org/10.1111/bjop.12764",
     "He, Wallis, Andres &amp; Rathje — British Journal of Psychology"),
 pub("NRP · 2024", "Using natural language processing to analyze text data in behavioral science",
     "https://doi.org/10.1038/s44159-024-00392-z",
     "Feuerriegel, Maarouf, Bär, … Rathje, … Van Bavel — Nature Reviews Psychology"),
])

OTHER = "".join([
 pub("PNAS · In press", "Liberal paternalism: Weak-victim narratives facilitate the disempowering treatment of refugees and low-income individuals", "",
     "Bauer, Rathje &amp; Walton — Proceedings of the National Academy of Sciences"),
 pub("Nature · 2026", "Investigating the analytical robustness of the social and behavioural sciences", "",
     "Aczel, Szaszi, Clelland, … Rathje, … Nosek — Nature"),
 pub("PNAS Nexus · 2026", "A megastudy of behavioral interventions to catalyze public, political, and financial climate advocacy",
     "https://doi.org/10.1093/pnasnexus/pgaf400",
     "Goldwert, Constantino, Patel, … Rathje, … Vlasceanu — PNAS Nexus"),
 pub("SPPC · 2026", "An identity-based approach to polarization and public health", "",
     "Pillai, Globig, Rathje, Sternisko, Thériault &amp; Van Bavel — Social and Personality Psychology Compass"),
 pub("JPCS · In press", "Bringing our tribes together: The promise and peril of interdisciplinary research on epistemically suspect beliefs", "",
     "Van Bavel, Pillai &amp; Rathje — Journal of Psychopathology and Clinical Science"),
 pub("Science · 2024", "Megastudy testing 25 treatments to reduce antidemocratic attitudes and partisan animosity",
     "https://doi.org/10.1126/science.adh4764",
     "Voelkel, Stagnaro, Chu, … Rathje, … Willer — Science"),
 pub("JESP · 2021", "Attending live theatre improves empathy, changes attitudes, and leads to pro-social behavior",
     "https://doi.org/10.1016/j.jesp.2021.104138",
     "Rathje, Hackel &amp; Zaki — Journal of Experimental Social Psychology"),
])

PUBS_BODY = f"""
<div class="wrap page-hero">
  <h1>Publications</h1>
</div>
<section>
  <div class="wrap">
    <div class="filter-pills" role="tablist" aria-label="Filter publications">
      <button data-f="all" class="active">All</button>
      <button data-f="social">Social Media</button>
      <button data-f="ai">AI</button>
      <button data-f="other">Other</button>
    </div>
    <div class="pub-cols" id="pubCols">
    <div class="pub-group" id="group-social">
      <h2>Social media</h2>
      <p class="group-note">Virality, polarization, misinformation, and interventions to fix our feeds.</p>
      {SOCIAL}
    </div>
    <div class="pub-group" id="group-ai">
      <h2>Artificial intelligence</h2>
      <p class="group-note">How humans interact with AI — and how AI can advance psychological science.</p>
      {AI}
    </div>
    <div class="pub-group" id="group-other" style="display:none">
      <h2>Other</h2>
      <p class="group-note">Selected work beyond social media and AI.</p>
      {OTHER}
    </div>
    </div>
    <p class="more-btn"><a class="btn ghost" href="https://scholar.google.com/citations?user=tw5jvawAAAAJ" target="_blank" rel="noopener">All 47 publications on Google Scholar</a></p>
  </div>
</section>
"""

# ---------------------------------------------------------------- people
PEOPLE_BODY = """
<div class="wrap page-hero">
  <h1>Who we are</h1>
</div>
<section>
  <div class="wrap">
    <div class="bio">
      <div class="avatar"><img src="images/steve.jpg" alt="Steve Rathje" onerror="this.parentNode.textContent='SR'"></div>
      <div>
        <h3>Steve Rathje</h3>
        <div class="role">Lab Director · Assistant Professor of Human-Computer Interaction</div>
        <p>Steve Rathje is an Assistant Professor of Human-Computer Interaction in the School of
           Computer Science at Carnegie Mellon University, with a courtesy appointment in the
           Department of Social and Decision Sciences. Previously, he was an NSF postdoctoral fellow
           at NYU. He received his PhD from the University of Cambridge, where he was a Gates
           Cambridge Scholar. Before that, he studied Psychology and Symbolic Systems as an
           undergraduate at Stanford University. He has published more than 45 academic papers on
           the psychology of technology in journals such as Nature, Science, and PNAS, and has
           received more than $4 million in grant funding for his work. He was included on the
           2025 Forbes 30 Under 30 list, received the SAGE Emerging Scholar Award from the Society
           for Personality and Social Psychology in 2026, and was named a Rising Star by the
           Association for Psychological Science in 2024. His dissertation received the Psychology
           of Technology Dissertation Award and was a finalist for the SESP Dissertation Award.
           Steve has discussed his work on CBS Mornings, the Discovery Channel, the Freakonomics
           podcast, and more. He has presented his work at the Aspen Ideas Festival, VivaTech, and
           several universities, including Harvard, Stanford, MIT, Brown, Columbia, Carnegie Mellon,
           USC, NYU, and the University of Cambridge. Steve is also interested in science
           communication, and his writing has appeared in the Washington Post, the Guardian, the
           New York Times, the Los Angeles Times, the Boston Globe, and Psychology Today. He also
           makes science communication videos on TikTok under the name
           <a href="https://www.tiktok.com/@stevepsychology" target="_blank" rel="noopener">@stevepsychology</a>.</p>
        <div class="bio-links">
          <a href="Steve-Rathje-CV.pdf" target="_blank" rel="noopener">CV</a>
          <a href="https://stevenrathje.com" target="_blank" rel="noopener">Website</a>
          <a href="https://www.hcii.cmu.edu/people/steve-rathje" target="_blank" rel="noopener">CMU page</a>
          <a href="https://scholar.google.com/citations?user=tw5jvawAAAAJ" target="_blank" rel="noopener">Scholar</a>
          <a href="mailto:srathje@andrew.cmu.edu">Email</a>
          <a class="ico" href="https://www.linkedin.com/in/steverathje/" target="_blank" rel="noopener" aria-label="LinkedIn" title="LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg></a>
          <a class="ico" href="https://twitter.com/steverathje2" target="_blank" rel="noopener" aria-label="X" title="X"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/></svg></a>
          <a class="ico" href="https://www.tiktok.com/@stevepsychology" target="_blank" rel="noopener" aria-label="TikTok" title="TikTok"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg></a>
        </div>
      </div>
    </div>
    <div class="bio">
      <div class="avatar"><img src="images/meryl.jpg" alt="Meryl Ye" onerror="this.parentNode.textContent='MY'"></div>
      <div>
        <h3>Meryl Ye</h3>
        <div class="role">PhD Student (2024–)</div>
        <p>Meryl studies the socioemotional effects of AI and designs longitudinal field experiments to test the impact of certain chatbot behaviors, such as sycophancy or expressed certainty.</p>
        <p class="key-papers"><span>Key papers:</span></p><ul class="key-papers-list"><li><a href="https://arxiv.org/abs/2605.21778" target="_blank" rel="noopener">What counts as AI sycophancy? A taxonomy and expert survey of a fragmented construct</a></li><li><a href="https://arxiv.org/abs/2607.25166" target="_blank" rel="noopener">Individual-level interventions against sycophantic AI reduce its appeal but not its persuasiveness</a></li></ul>
        <div class="bio-links"><a href="https://merylye.github.io/" target="_blank" rel="noopener">Website</a><a href="mailto:merylye@cmu.edu">Email</a></div>
      </div>
    </div>
    <div class="bio">
      <div class="avatar"><img src="images/kevin.jpg" alt="Kevin Hernandez" onerror="this.parentNode.textContent='KH'"></div>
      <div>
        <h3>Kevin Hernandez</h3>
        <div class="role">PhD Student (2026–)</div>
        <p>Kevin studies the impact of AI “dark patterns” using experimental methods, and studies how AI behavior can lead us to drift from our goals using field studies.</p>
        <p class="key-papers"><span>Key paper:</span></p><ul class="key-papers-list"><li>Praise is more obvious, agreement is more harmful: Two forms of AI sycophancy have different consequences (preprint available soon)</li></ul>
        <div class="bio-links"><a href="https://kevvinnnh.github.io/" target="_blank" rel="noopener">Website</a><a href="mailto:kevinher@andrew.cmu.edu">Email</a></div>
      </div>
    </div>
    <div class="bio">
      <div class="avatar"><img src="images/changyang.jpg" alt="Changyang Wu" onerror="this.parentNode.textContent='CW'"></div>
      <div>
        <h3>Changyang Wu</h3>
        <div class="role">PhD Student (2026–)</div>
        <p>Changyang studies the impact of AI personalization using longitudinal field experiments. He also has conducted work on how biased prompting impacts AI output and attitudes, and the impact of AI-generated content on social media.</p>
        <p class="key-papers"><span>Key paper:</span></p><ul class="key-papers-list"><li><a href="https://arxiv.org/abs/2611.35492" target="_blank" rel="noopener">AI writing on social media is associated with greater engagement and productivity</a></li></ul>
        <div class="bio-links"><a href="https://sc.cs.cmu.edu/people/students/changyang-wu.html" target="_blank" rel="noopener">CMU page</a><a href="mailto:changyaw@andrew.cmu.edu">Email</a></div>
      </div>
    </div>
    <div class="affiliates">
      <h2>Research assistants and lab affiliates</h2>
      <ul class="aff-list">
        <li><b>Victoria Oldemburgo de Mello</b><span>Affiliated Postdoc</span></li>
        <li><b>Yutong Zhang</b><span>Affiliated Graduate Student</span></li>
        <li><b>Connor Leshner</b><span>Affiliated Graduate Student</span></li>
        <li><b>Johnny Yao</b><span>Undergraduate Research Assistant</span></li>
        <li><b>Meghna Adduri</b><span>Undergraduate Research Assistant</span></li>
      </ul>
    </div>
  </div>
</section>
"""

# ---------------------------------------------------------------- media
MEDIA_BODY = """
<div class="wrap page-hero">
  <h1>Media</h1>
</div>
<section>
  <div class="wrap">
    <a class="feature" href="https://www.cmu.edu/news/stories/archives/2026/december/the-surprising-ways-social-media-and-ai-impact-users-on-and-offline" target="_blank" rel="noopener">
      <div class="feature-img"><img src="images/lab-meeting.jpg" alt="A lab meeting"></div>
      <div class="feature-text">
        <div class="podcast-eyebrow">Carnegie Mellon University News · 2026</div>
        <div class="feature-title">The Surprising Ways Social Media and AI Impact Users On and Offline</div>
        <div class="feature-more">Read the profile →</div>
      </div>
    </a>
    <div class="section-head"><h2 class="sub">Press coverage</h2></div>
    <p class="press-logos" style="margin-bottom:56px">Our research has been covered by the <strong><a href="https://www.nytimes.com/2022/10/06/opinion/elon-musk-twitter.html" target="_blank" rel="noopener">New York Times</a></strong> ·
      <strong><a href="https://www.washingtonpost.com/politics/2021/07/13/why-facebook-really-really-doesnt-want-discourage-extremism/" target="_blank" rel="noopener">Washington Post</a></strong> · <strong><a href="https://www.bbc.com/news/technology-57558028" target="_blank" rel="noopener">BBC</a></strong> · <strong><a href="https://www.nbcnews.com/tech/tech-news/go-viral-social-media-attack-political-opponent-study-says-rcna1277" target="_blank" rel="noopener">NBC</a></strong> ·
      <strong><a href="https://www.wsj.com/articles/reason-why-you-should-attend-live-theater-11636403394" target="_blank" rel="noopener">Wall Street Journal</a></strong> · <strong><a href="https://www.theatlantic.com/magazine/archive/2022/05/social-media-democracy-trust-babel/629369/" target="_blank" rel="noopener">The Atlantic</a></strong> ·
      <strong><a href="https://www.theguardian.com/education/2021/jun/30/critical-race-theory-rightwing-social-media-viral-video" target="_blank" rel="noopener">The Guardian</a></strong> · <strong><a href="https://www.youtube.com/watch?v=WLfr7sU5W2E" target="_blank" rel="noopener">60 Minutes</a></strong> and more.</p>
    <div class="section-head"><h2 class="sub">Selected media appearances</h2></div>
    <div class="video-grid">
      <figure class="vid">
        <iframe src="https://www.youtube.com/embed/lLvywTb7tf0" title="CBS Mornings appearance" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>
        <figcaption><b>CBS Mornings</b></figcaption>
      </figure>
      <figure class="vid">
        <iframe src="https://www.youtube.com/embed/5VorYAlj3OQ" title="Discovery Channel appearance" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>
        <figcaption><b>Discovery Channel</b></figcaption>
      </figure>
      <figure class="vid">
        <iframe src="https://www.youtube.com/embed/qF_ic4m_4h4?start=2296" title="Aspen Ideas Festival appearance" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>
        <figcaption><b>Aspen Ideas Festival</b></figcaption>
      </figure>
    </div>
    <div class="section-head"><h2 class="sub">Science communication videos</h2></div>
    <div class="tiktok-grid">
      <figure class="tt">
        <iframe src="https://www.tiktok.com/embed/v2/7207531638555741446" title="TikTok by @stevepsychology" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>
      </figure>
      <figure class="tt">
        <iframe src="https://www.tiktok.com/embed/v2/7568992502691138839" title="TikTok by @stevepsychology" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>
      </figure>
      <figure class="tt">
        <iframe src="https://www.tiktok.com/embed/v2/7669493724459699478" title="TikTok by @stevepsychology" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>
      </figure>
    </div>
    <p class="more-btn" style="margin-bottom:56px"><a class="btn ghost" href="https://www.tiktok.com/@stevepsychology" target="_blank" rel="noopener">More on @stevepsychology</a></p>
    <div class="section-head"><h2 class="sub">Podcasts</h2></div>
    <div class="video-grid" style="margin-bottom:24px">
      <figure class="vid">
        <iframe src="https://www.youtube.com/embed/SNweVYyzOvk" title="Andrew Yang Podcast: Curing Brainrot" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>
        <figcaption><b>Andrew Yang Podcast</b> <span>— Curing Brainrot</span></figcaption>
      </figure>
      <figure class="vid">
        <iframe src="https://www.youtube.com/embed/9uNoCf8GiY8?start=3357" title="The Downside with Gianmarco Soresi: The Stanford Podcast Experiment" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>
        <figcaption><b>The Downside with Gianmarco Soresi</b> <span>— The Stanford Podcast Experiment</span></figcaption>
      </figure>
      <figure class="vid">
        <iframe src="https://www.youtube.com/embed/QqFkGhDovF8" title="Hypercommunication with Caitlin Begg: Psychology of AI" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>
        <figcaption><b>Hypercommunication with Caitlin Begg</b> <span>— Psychology of AI</span></figcaption>
      </figure>
    </div>
    <a class="podcast-banner" href="https://freakonomics.com/podcast/why-is-u-s-media-so-negative/" target="_blank" rel="noopener">
      <span class="podcast-eyebrow">Podcast</span>
      <span class="podcast-title">Freakonomics Radio</span>
      <span class="podcast-sub">"Why Is U.S. Media So Negative?" — listen&nbsp;→</span>
    </a>
    <a class="podcast-banner" href="https://caitlinbegg.substack.com/p/psychology-of-virality-with-professor-3de" target="_blank" rel="noopener">
      <span class="podcast-eyebrow">Podcast</span>
      <span class="podcast-title">Hypercommunication with Caitlin Begg</span>
      <span class="podcast-sub">"Psychology of Virality" — listen&nbsp;→</span>
    </a>
    <a class="podcast-banner" href="https://open.spotify.com/episode/7CoKK7v3p1kAYAwRi3tPXU" target="_blank" rel="noopener">
      <span class="podcast-eyebrow">Podcast</span>
      <span class="podcast-title">Stanford Psychology Podcast</span>
      <span class="podcast-sub">listen on Spotify&nbsp;→</span>
    </a>
    <a class="podcast-banner" href="https://www.youtube.com/watch?v=YrDV7NS4Ze0" target="_blank" rel="noopener">
      <span class="podcast-eyebrow">Podcast</span>
      <span class="podcast-title">Andrew Yang Podcast</span>
      <span class="podcast-sub">"The Science Behind Why Social Media Makes Us Miserable" — watch on YouTube&nbsp;→</span>
    </a>

    
    <div class="section-head"><h2 class="sub">Op-eds</h2></div>
    <ul class="media-list" style="padding-left:0;margin-bottom:56px">
      <li><b><a href="https://www.nytimes.com/2024/08/14/opinion/new-york-times-endorsements.html" target="_blank" rel="noopener">Re “Why Schools Are Pushing Laws to Ban Smartphones” (Business, Aug. 14)</a></b> <span>— New York Times letter to the editor</span></li>
      <li><b><a href="https://www.bostonglobe.com/2023/12/07/opinion/rathje-van-bavel-paradox-of-internet-virality/" target="_blank" rel="noopener">Why we click on stuff we know we won't like</a></b> <span>— Boston Globe op-ed</span></li>
      <li><b><a href="https://www.washingtonpost.com/politics/2021/07/13/why-facebook-really-really-doesnt-want-discourage-extremism/" target="_blank" rel="noopener">Why Facebook really, really doesn't want to prevent extremism</a></b> <span>— Washington Post op-ed</span></li>
      <li><b><a href="https://www.latimes.com/opinion/story/2021-05-02/theater-empathy-live-performance-psychology" target="_blank" rel="noopener">Why theater makes us better people. Bring it back.</a></b> <span>— Los Angeles Times op-ed</span></li>
      <li><b><a href="https://www.theguardian.com/science/head-quarters/2017/jul/20/the-power-of-framing-its-not-what-you-say-its-how-you-say-it" target="_blank" rel="noopener">The power of framing: it’s not what you say, it’s how you say it</a></b> <span>— The Guardian</span></li>
      <li><b><a href="https://www.psychologytoday.com/us/blog/words-matter/201810/why-people-ignore-facts" target="_blank" rel="noopener">Why People Ignore Facts</a></b> <span>— Psychology Today</span></li>
    </ul>
  </div>
</section>
"""

# ---------------------------------------------------------------- join
JOIN_BODY = """
<div class="wrap page-hero">
  <h1>Work with us</h1>
</div>
<section>
  <div class="wrap">
    <div class="cards">
      <div class="card">
        <h3>Prospective PhD students</h3>
        <p>If you're a prospective PhD student, apply to the
           <a href="https://www.hcii.cmu.edu/academics/hcii-phd" target="_blank" rel="noopener">HCII PhD program</a>.
           Feel free to email me in advance, but I will not have time to take meetings with
           prospective students in advance, and will also not have time to reply to all emails.</p>
      </div>
      <div class="card">
        <h3>Postdocs</h3>
        <p>If you are interested in doing a postdoc in the lab, I encourage you to consider applying
           for external sources of funding (like
           <a href="https://carnegiebosch.cmu.edu/fellowships/index.html" target="_blank" rel="noopener">this one</a>).
           I am also currently looking for a postdoc to help work on longitudinal field experiments
           to test the causal impact of specific chatbot behaviors on mental health and social
           behavior, funded by a recent grant from the Huo Family Foundation. Please
           <a href="mailto:srathje@andrew.cmu.edu">email me</a> if this sounds interesting.</p>
      </div>
      <div class="card">
        <h3>Undergrad &amp; masters students</h3>
        <p>We also frequently work with undergrads and masters students as research assistants.
           Undergrad and masters students typically work closely with a grad student and help with a
           current project led by a grad student. If you are interested in working with me,
           <a href="mailto:srathje@andrew.cmu.edu">email me</a> or one of my
           <a href="people.html">current grad students</a>.</p>
      </div>
    </div>
    <div class="cta-row" style="margin-top:36px">
      <a class="btn primary" href="mailto:srathje@andrew.cmu.edu">Email the lab</a>
    </div>
    <p class="email-note">Note: please do not send me any AI-generated emails. I want to hear your own voice.</p>
  </div>
</section>
"""

INSIDE_BODY = """
<div class="wrap page-hero">
  <h1>Inside the lab</h1>
  <p>Our lab holds weekly lab meetings, weekly 1:1 meetings with PhD students, and social
     events, such as trips to the theater. We are a highly collaborative lab and believe in the
     importance of building a positive and cohesive lab community.</p>
</div>
<section>
  <div class="wrap">
    <div class="lab-photos">
      <figure class="lp lp-big"><img src="images/lab-1on1.jpg" alt="Steve Rathje talking with a PhD student across a desk" loading="lazy"><figcaption>Weekly 1:1 meeting with PhD student</figcaption></figure>
      <figure class="lp lp-big"><img src="images/lab-conversation.jpg" alt="Steve Rathje talking with a student at a laptop in the lab" loading="lazy"><figcaption>Weekly lab meeting</figcaption></figure>
      <figure class="lp"><img src="images/lab-meeting.jpg" alt="A lab meeting" loading="lazy"><figcaption>Weekly lab meeting</figcaption></figure>
      <figure class="lp"><img src="images/lab-theater.jpg" alt="Lab members holding up programs at a musical" loading="lazy" style="object-position:50% 40%"><figcaption>Lab theater trip</figcaption></figure>
      <figure class="lp"><img src="images/lab-whiteboard.jpg" alt="Steve Rathje writing on a whiteboard" loading="lazy"><figcaption>Weekly 1:1 meeting with PhD student</figcaption></figure>
      <figure class="lp"><img src="images/lab-room.jpg" alt="Lab members around a table during a presentation" loading="lazy"><figcaption>Weekly lab meeting</figcaption></figure>
    </div>
    <p class="photo-credit">Some photos by Carnegie Mellon University.</p>
  </div>
</section>
"""

GRANTS_BODY = """
<div class="wrap page-hero">
  <h1>Current grants and projects</h1>
  <p>These are the main grants funding the lab's current work:</p>
</div>
<section>
  <div class="wrap">
    <div class="cards grants">
      <div class="card">
        <div class="kp-venue">National Science Foundation · 2026–2029</div>
        <h3>Understanding the impact of overly agreeable AI chatbots</h3>
        <p>This three year grant uses longitudinal field experiments using browser extensions to
           test the causal impact of making chatbots less sycophantic.</p>
        <p class="grant-people">PI: Steve Rathje. Co-Is: Robert Kraut and Jay J. Van Bavel.</p>
        <div class="links"><a href="https://www.nsf.gov/awardsearch/showAward?AWD_ID=2616250" target="_blank" rel="noopener">View the NSF award →</a></div>
      </div>
      <div class="card">
        <div class="kp-venue">Huo Family Foundation Junior Faculty Grant · 2026–2029</div>
        <h3>A longitudinal RCT testing the causal impact of AI chatbot affordances on mental health</h3>
        <p>This three year grant uses longitudinal field experiments to test the impact of certain
           chatbot behaviors (including sycophancy, personalization, and lack of friction) on mental
           health and social behaviors.</p>
        <p class="grant-people">PI: Steve Rathje.</p>
        <div class="links"><a href="https://huofamilyfoundation.org/our-grants/junior-faculty-research-grants/" target="_blank" rel="noopener">Huo Family Foundation Junior Faculty Research Grants →</a></div>
      </div>
    </div>
  </div>
</section>
"""

page("index.html", "Psychology of Technology Lab — Carnegie Mellon University",
     "The Psychology of Technology Lab at Carnegie Mellon University, led by Steve Rathje, studies how social media and AI shape belief, emotion, and division.",
     INDEX_BODY.replace("__KP_GRID__", KP_GRID), INDEX_SCRIPT + KP_TAP_JS)
PUBS_SCRIPT = """
<script>
const pills=document.querySelectorAll('.filter-pills button');
const cols=document.getElementById('pubCols');
const gS=document.getElementById('group-social'), gA=document.getElementById('group-ai');
pills.forEach(btn=>btn.addEventListener('click',()=>{
  pills.forEach(x=>x.classList.remove('active'));
  btn.classList.add('active');
  const f=btn.dataset.f;
  const gO=document.getElementById('group-other');
  gS.style.display=(f==='ai'||f==='other')?'none':'';
  gA.style.display=(f==='social'||f==='other')?'none':'';
  gO.style.display=(f==='other')?'':'none';
  cols.style.gridTemplateColumns=(f==='all')?'':'1fr';
}));
</script>"""

page("publications.html", "Publications — Psychology of Technology Lab",
     "Key publications from the Psychology of Technology Lab, organized by social media and AI.",
     PUBS_BODY, PUBS_SCRIPT + KP_TAP_JS)
page("people.html", "People — Psychology of Technology Lab",
     "Meet the members of the Psychology of Technology Lab at Carnegie Mellon University.",
     PEOPLE_BODY)
page("media.html", "Media — Psychology of Technology Lab",
     "TV appearances, podcasts, videos, and press coverage from the Psychology of Technology Lab.",
     MEDIA_BODY)
page("join.html", "Work With Us — Psychology of Technology Lab",
     "Join the Psychology of Technology Lab: PhD, research assistant, and collaboration opportunities.",
     JOIN_BODY)
page("inside.html", "Inside the Lab — Psychology of Technology Lab",
     "Photos from inside the Psychology of Technology Lab at Carnegie Mellon University.",
     INSIDE_BODY)
page("grants.html", "Current Grants and Projects — Psychology of Technology Lab",
     "Current grants and projects at the Psychology of Technology Lab at Carnegie Mellon University.",
     GRANTS_BODY)

# ---------------------------------------------------------------- one-page site
# ONE_PAGE = True : the whole site is a single scrolling page (index.html); the old page addresses
#                   (publications.html, people.html, ...) redirect to their section.
# ONE_PAGE = False: back to the separate pages built above. Change the flag and run this script again.
ONE_PAGE = True

import re as _re
def _sec(anchor, body):
    body = _re.sub(r"<h1>(.*?)</h1>", r'<h2 class="sec-title">\1</h2>', body, flags=_re.S)
    return f'<div class="page-sec" id="{anchor}">\n{body}\n</div>\n'
_home = INDEX_BODY.replace("__KP_GRID__", KP_GRID)
_home = _re.sub(r'\s*<p class="more-btn">.*?</p>', "", _home, flags=_re.S)      # the publications list is just below now
ONE_BODY = (_home + _sec("publications", PUBS_BODY) + _sec("grants", GRANTS_BODY)
            + _sec("people", PEOPLE_BODY) + _sec("inside-lab", INSIDE_BODY) + _sec("media", MEDIA_BODY) + _sec("join", JOIN_BODY))
SPY = """
<script>
// highlight the nav link for the section in view
(function(){
  const links=[...document.querySelectorAll('.nav-menu a[href^="#"]')];
  const map=new Map(links.map(a=>[a.getAttribute('href').slice(1),a]));
  const secs=[...map.keys()].map(id=>document.getElementById(id)).filter(Boolean);
  const set=()=>{let cur=null; const y=window.scrollY+120;
    secs.forEach(s=>{if(s.getBoundingClientRect().top+window.scrollY<=y) cur=s.id;});
    links.forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+cur));};
  addEventListener('scroll',set,{passive:true}); set();
})();
</script>"""
ANCHORS = {"publications.html": "publications", "grants.html": "grants", "people.html": "people", "inside.html": "inside-lab",
           "media.html": "media", "join.html": "join"}
if ONE_PAGE:
    page("index.html", "Psychology of Technology Lab — Carnegie Mellon University",
         "The Psychology of Technology Lab at Carnegie Mellon University, led by Steve Rathje, studies how social media and AI shape belief, emotion, and division.",
         ONE_BODY, INDEX_SCRIPT + KP_TAP_JS + PUBS_SCRIPT + SPY)
    _h = (ROOT / "index.html").read_text()
    _h = _h.replace('href="index.html#', 'href="#').replace('href="index.html"', 'href="#top"')
    for f, anc in ANCHORS.items(): _h = _h.replace(f'href="{f}"', f'href="#{anc}"')
    _h = _h.replace("<body>", '<body class="onepage">', 1)
    (ROOT / "index.html").write_text(_h)
    for f, anc in ANCHORS.items():
        (ROOT / f).write_text(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<title>Psychology of Technology Lab</title>
<link rel="canonical" href="{SITE}#{anc}">
<meta http-equiv="refresh" content="0; url=index.html#{anc}">
<script>location.replace("index.html#{anc}")</script>
</head><body><p><a href="index.html#{anc}">Continue to the Psychology of Technology Lab</a></p></body></html>
""")
        print("redirect", f)
if (ROOT / "onepage.html").exists(): (ROOT / "onepage.html").unlink()
print("done")
