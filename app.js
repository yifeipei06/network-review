/* ==========================================================================
   NETLAB · 计算机网络期末复习站
   Offline, no external dependencies.
   ========================================================================== */
(function () {
  "use strict";

  const DATA = window.REVIEW_DATA;
  if (!DATA) {
    document.body.innerHTML = '<div class="wrap" style="padding:60px 0"><h1>数据加载失败</h1><p>请确认 data.js 与 index.html 在同一目录。</p></div>';
    return;
  }

  const $ = (selector, root) => (root || document).querySelector(selector);
  const $$ = (selector, root) => Array.from((root || document).querySelectorAll(selector));
  const STORAGE_KEY = "netreview.final.v1";
  const BIG_TOTAL = DATA.bigs.length;
  const MC_TOTAL = DATA.mc.length;

  const store = {
    answers: {},
    bigViewed: [],
    filter: "all",
    wrongOnly: false,
    current: 0
  };

  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
    if (saved && typeof saved === "object") {
      store.answers = saved.answers && typeof saved.answers === "object" ? saved.answers : {};
      store.bigViewed = Array.isArray(saved.bigViewed) ? saved.bigViewed : [];
      store.filter = typeof saved.filter === "string" ? saved.filter : "all";
      store.wrongOnly = Boolean(saved.wrongOnly);
      store.current = Number.isInteger(saved.current) ? saved.current : 0;
    }
  } catch (error) {
    /* localStorage may be unavailable on file:// in some browsers. */
  }

  let viewed = new Set(store.bigViewed);
  let currentPage = "home";
  let toastTimer = null;
  let lastLightboxFocus = null;

  const chaptersById = Object.fromEntries(DATA.chapters.map((chapter) => [chapter.id, chapter]));
  const validFilters = new Set(["all"].concat(DATA.chapters.map((chapter) => chapter.id)));

  function saveStore() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify({
        answers: store.answers,
        bigViewed: Array.from(viewed),
        filter: store.filter,
        wrongOnly: store.wrongOnly,
        current: store.current
      }));
    } catch (error) {
      /* ignore */
    }
  }

  function answeredCount() {
    return Object.keys(store.answers).length;
  }

  function correctCount() {
    return Object.values(store.answers).filter((record) => record.correct).length;
  }

  function visibleQuestions() {
    let list = DATA.mc;
    if (store.filter !== "all") {
      list = list.filter((question) => question.chapter === store.filter);
    }
    if (store.wrongOnly) {
      list = list.filter((question) => {
        const record = store.answers[question.id];
        return record && !record.correct;
      });
    }
    return list;
  }

  function updateProgressUI() {
    const total = MC_TOTAL + BIG_TOTAL;
    const done = answeredCount() + viewed.size;
    const percent = Math.round((done / total) * 100);
    const bar = $("#home-progress-bar");
    const text = $("#home-progress-text");
    const note = $("#home-progress-note");
    if (bar) bar.style.width = percent + "%";
    if (text) text.textContent = done + " / " + total;
    if (note) {
      if (done === 0) {
        note.textContent = "刷完 25 道选择、看完 5 道大题，进度条就会走满。";
      } else if (done >= total) {
        note.textContent = "30 / 30，全部摸过一遍了。考前再回来看错题和踩分点。";
      } else {
        note.textContent = "已答对 " + correctCount() + " 题，已展开 " + viewed.size + " 道大题。";
      }
    }
    renderHomeBigList();
  }

  function showToast(message) {
    const toast = $("#toast");
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add("show");
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => toast.classList.remove("show"), 2200);
  }

  /* ----------------------------------------------------------------------
     Home
     ---------------------------------------------------------------------- */
  function renderHomeBigList() {
    const list = $("#home-big-list");
    if (!list) return;
    list.innerHTML = DATA.bigs.map((big) => {
      const isViewed = viewed.has(big.id);
      return `<li>
        <span class="board-no">0${big.number}</span>
        <span class="board-title">${big.title.replace(/：.*$/, "")}</span>
        <span class="board-sub">${isViewed ? "已看 ✓" : "待看"}</span>
      </li>`;
    }).join("");
  }

  function renderHomeQuotes() {
    const target = $("#teacher-quotes");
    if (!target) return;
    target.innerHTML = DATA.teacher_quotes.map(([label, text], index) => `
      <article class="quote-card">
        <p class="quote-label">TEACHER SAYS / 0${index + 1}</p>
        <h3>${label}</h3>
        <p>${text}</p>
      </article>
    `).join("");
  }

  function renderHomeBigs() {
    const target = $("#home-bigs");
    if (!target) return;
    target.innerHTML = DATA.bigs.map((big) => `
      <a class="big-overview-card" href="#/big/${big.id}">
        <div class="big-overview-top">
          <span class="big-overview-num">0${big.number}</span>
          <span class="big-overview-arrow">看题 ↗</span>
        </div>
        <h3>${big.title}</h3>
        <p>${big.summary}</p>
        <div class="big-overview-meta">
          <span class="origin ${big.origin.startsWith("作业") ? "homework" : "extra"}">${big.origin}</span>
          <span class="badge">${chaptersById[big.chapter].name}</span>
        </div>
      </a>
    `).join("");
  }

  function renderChapterBars() {
    const target = $("#chapter-bars");
    if (!target) return;
    const max = Math.max(...DATA.chapters.map((chapter) => DATA.mc.filter((q) => q.chapter === chapter.id).length));
    target.innerHTML = DATA.chapters.map((chapter) => {
      const count = DATA.mc.filter((q) => q.chapter === chapter.id).length;
      const width = max ? Math.max(8, Math.round((count / max) * 100)) : 0;
      return `<div class="chapter-bar-row">
        <span class="chapter-bar-label">${chapter.short}</span>
        <div class="chapter-bar-track"><i style="width:${width}%;--bar-color:${chapter.color}"></i></div>
        <span class="chapter-bar-count">${count}</span>
      </div>`;
    }).join("");
  }

  /* ----------------------------------------------------------------------
     Focus
     ---------------------------------------------------------------------- */
  function renderFocus() {
    const bigMap = $("#focus-bigmap");
    if (bigMap) {
      bigMap.innerHTML = DATA.bigs.map((big) => `
        <a class="focus-link-card" href="#/big/${big.id}">
          <span>BIG 0${big.number} / ${big.origin.startsWith("作业") ? "原题" : "补充"}</span>
          <b>${big.title.split("：")[0]}</b>
          <small>${big.source}</small>
        </a>
      `).join("");
    }

    const grid = $("#focus-grid");
    if (!grid) return;
    grid.innerHTML = DATA.chapters.map((chapter) => {
      const count = DATA.mc.filter((q) => q.chapter === chapter.id).length;
      const points = chapter.points.map((point) => `
        <li>
          <span class="point-star ${point.star ? "" : "muted"}" aria-label="${point.star ? "重点" : "了解"}">${point.star ? "★" : "☆"}</span>
          <div><h4>${point.title}</h4><p>${point.detail}</p></div>
        </li>
      `).join("");
      return `<article class="focus-card" style="--chapter-color:${chapter.color}">
        <div class="focus-card-head">
          <h2>${chapter.name}</h2>
          <span class="focus-count">选择题 ${count} 道</span>
        </div>
        <p class="focus-teacher">${chapter.teacher}</p>
        <ul class="focus-points">${points}</ul>
      </article>`;
    }).join("");
  }

  /* ----------------------------------------------------------------------
     Courseware
     ---------------------------------------------------------------------- */
  function renderCourseware() {
    const gaps = $("#courseware-gaps");
    if (gaps) {
      gaps.innerHTML = DATA.courseware_gaps.map((gap, index) => `
        <article class="cw-gap-card">
          <span class="cw-gap-no">GAP 0${index + 1}</span>
          <h3>${gap.title}</h3>
          <p>${gap.text}</p>
        </article>
      `).join("");
    }

    const lectures = $("#lecture-grid");
    if (lectures) {
      lectures.innerHTML = DATA.lectures.map((lecture) => {
        const chapter = chaptersById[lecture.chapter];
        return `<article class="lecture-card" style="--lecture-color:${chapter.color}">
          <div class="lecture-top">
            <span class="lecture-date">${lecture.date}</span>
            <span class="lecture-no">L${String(lecture.no).padStart(2, "0")}</span>
          </div>
          <h3>${lecture.title}</h3>
          <p>${lecture.topics}</p>
          <div class="lecture-exam"><b>考法｜</b>${lecture.exam}</div>
        </article>`;
      }).join("");
    }

    const cards = $("#courseware-grid");
    if (cards) {
      cards.innerHTML = DATA.courseware.map((item) => {
        const chapter = chaptersById[item.chapter];
        return `<article class="cw-card" style="--cw-color:${chapter.color}">
          <div class="cw-card-head">
            <div>
              <p class="section-kicker">${item.source}</p>
              <h2>${item.title}</h2>
            </div>
            <span class="cw-chapter">${chapter.name}</span>
          </div>
          <p class="cw-intro">${item.intro}</p>
          <ul class="cw-points">
            ${item.points.map(([label, text]) => `<li><b>${label}</b><span>${text}</span></li>`).join("")}
          </ul>
          <div class="cw-exam"><b>考试落点｜</b>${item.exam}</div>
        </article>`;
      }).join("");
    }
  }

  /* ----------------------------------------------------------------------
     Quiz
     ---------------------------------------------------------------------- */
  function recordAnswer(question, choice) {
    if (store.answers[question.id]) return;
    const record = {
      choice: choice,
      correct: choice === question.answer
    };
    store.answers[question.id] = record;
    saveStore();
    updateProgressUI();
    renderQuiz();
  }

  function retryQuestion(question) {
    delete store.answers[question.id];
    saveStore();
    updateProgressUI();
    renderQuiz();
  }

  function renderQuizFilters() {
    const target = $("#quiz-filters");
    if (!target) return;
    const items = [{ id: "all", short: "全部", count: MC_TOTAL }].concat(DATA.chapters.map((chapter) => ({
      id: chapter.id,
      short: chapter.short,
      count: DATA.mc.filter((q) => q.chapter === chapter.id).length
    })));
    target.innerHTML = items.map((item) => `
      <button class="pill ${store.filter === item.id ? "active" : ""}" type="button" data-filter="${item.id}">
        ${item.id === "all" ? "全部" : item.short} ${item.count}
      </button>
    `).join("");
  }

  function renderAnswerGrid(visibleList) {
    const target = $("#answer-grid");
    if (!target) return;
    const currentId = visibleList[store.current] ? visibleList[store.current].id : "";
    target.innerHTML = DATA.mc.map((question) => {
      const record = store.answers[question.id];
      const status = record ? (record.correct ? "correct" : "wrong") : "";
      const classes = ["answer-cell", status, record ? "answered" : "", question.id === currentId ? "current" : ""].filter(Boolean).join(" ");
      return `<button class="${classes}" type="button" data-answer-id="${question.id}" aria-label="第 ${question.number} 题${record ? (record.correct ? "，答对" : "，答错") : "，未答"}">${question.number}</button>`;
    }).join("");
  }

  function renderAnswerKey() {
    const target = $("#answer-key");
    if (!target) return;
    target.innerHTML = DATA.mc.map((question) => `<span>${question.number}. <b>${question.answer}</b></span>`).join("");
  }

  function renderQuizStats() {
    const answered = answeredCount();
    const correct = correctCount();
    const wrong = answered - correct;
    const rate = answered ? Math.round((correct / answered) * 100) + "%" : "—";
    const badge = $("#quiz-score-badge");
    if (badge) badge.textContent = correct + " / " + answered;
    const correctEl = $("#quiz-correct-count");
    const wrongEl = $("#quiz-wrong-count");
    const rateEl = $("#quiz-rate");
    if (correctEl) correctEl.textContent = String(correct);
    if (wrongEl) wrongEl.textContent = String(wrong);
    if (rateEl) rateEl.textContent = rate;
    const wrongButton = $("#quiz-wrong-only");
    if (wrongButton) {
      wrongButton.setAttribute("aria-pressed", String(store.wrongOnly));
      wrongButton.textContent = store.wrongOnly ? "显示全部题目" : "只看错题";
    }
  }

  function renderQuestion(question, visibleList) {
    const stage = $("#quiz-stage");
    if (!stage) return;
    const chapter = chaptersById[question.chapter];
    const record = store.answers[question.id];
    const answered = Boolean(record);
    const diffClass = question.difficulty === "基础" ? "basic" : question.difficulty === "核心" ? "core" : "hard";
    const options = question.options.map((option) => {
      let classes = "option";
      let mark = "";
      if (answered) {
        classes += " dim";
        classes += " answered";
        if (option.key === question.answer) classes += " correct";
        if (option.key === record.choice) {
          classes += " selected";
          if (option.key !== question.answer) classes += " wrong";
        }
      }
      if (answered && option.key === record.choice && option.key === question.answer) {
        mark = "✓ 你的选择";
      } else if (answered && option.key === question.answer) {
        mark = "✓ 正确答案";
      } else if (answered && option.key === record.choice) {
        mark = "✗ 你的选择";
      }
      return `<button class="${classes}" type="button" data-choice="${option.key}" ${answered ? "disabled" : ""} aria-pressed="${answered && option.key === record.choice}">
        <span class="option-key">${option.key}</span>
        <span class="option-text">${option.text}</span>
        ${mark ? `<span class="option-mark">${mark}</span>` : ""}
      </button>`;
    }).join("");

    let feedback = "";
    if (answered) {
      const correct = record.correct;
      feedback = `<div class="feedback ${correct ? "correct" : "wrong"}">
        <div class="feedback-head">
          <strong>${correct ? "答对了，这题拿下。" : "这题要再看一遍。"}</strong>
          <span>正确答案：${question.answer}</span>
        </div>
        <p><span class="explain-label">WHY</span>${question.explanation}</p>
        ${question.trap ? `<div class="trap-box"><b>题眼｜</b>${question.trap}</div>` : ""}
        <button class="text-btn" type="button" data-retry="${question.id}">重做本题</button>
      </div>`;
    } else {
      feedback = `<div class="trap-box"><b>先想再看｜</b>这题对应「${question.point}」。选出答案后会自动显示解释；不要先翻答题卡。</div>`;
    }

    stage.innerHTML = `<article class="question-card">
      <div class="q-badges">
        <span class="badge chapter" style="--badge-color:${chapter.color}">${chapter.name}</span>
        <span class="badge">${question.original}</span>
        <span class="badge ${diffClass}">${question.difficulty}</span>
        <span class="badge">${question.source}</span>
      </div>
      <div class="question-meta-line">
        <span class="question-number">Q${question.number}</span>
        <span class="badge">${question.point}</span>
      </div>
      <h2 class="question-stem">${question.stem}</h2>
      ${question.context ? `<div class="question-context">${question.context}</div>` : ""}
      ${question.image ? `<figure class="question-figure"><img src="${question.image}" alt="${question.imageAlt || "题目配图"}" loading="lazy"></figure>` : ""}
      <div class="option-list" role="group" aria-label="选项">${options}</div>
      ${feedback}
    </article>`;
  }

  function renderQuiz() {
    if (!validFilters.has(store.filter)) store.filter = "all";
    const list = visibleQuestions();
    if (store.current < 0) store.current = 0;
    if (store.current >= list.length) store.current = Math.max(0, list.length - 1);

    renderQuizFilters();
    renderAnswerGrid(list);
    renderAnswerKey();
    renderQuizStats();

    const stage = $("#quiz-stage");
    const prev = $("#quiz-prev");
    const next = $("#quiz-next");
    const position = $("#quiz-position");
    if (!stage) return;

    if (!list.length) {
      if (position) position.textContent = "0 / 0";
      if (prev) prev.disabled = true;
      if (next) next.disabled = true;
      stage.innerHTML = `<div class="quiz-empty">
        <strong>${store.wrongOnly ? "这组里没有错题" : "这个范围还没有题目"}</strong>
        <p>${store.wrongOnly ? "换一组章节，或者把错题清空后再来。" : "试试切换到全部题目。"}</p>
        <button class="btn btn-soft" type="button" data-clear-filters>回到全部题目</button>
      </div>`;
    } else {
      const question = list[store.current];
      if (position) position.textContent = (store.current + 1) + " / " + list.length;
      if (prev) prev.disabled = store.current === 0;
      if (next) next.disabled = store.current === list.length - 1;
      renderQuestion(question, list);
    }
  }

  function goToQuestion(index) {
    const list = visibleQuestions();
    if (!list.length) return;
    store.current = Math.max(0, Math.min(list.length - 1, index));
    saveStore();
    renderQuiz();
  }

  function moveQuestion(delta) {
    const list = visibleQuestions();
    if (!list.length) return;
    goToQuestion(store.current + delta);
  }

  /* ----------------------------------------------------------------------
     Big questions
     ---------------------------------------------------------------------- */
  function renderBigs() {
    const target = $("#big-list");
    if (!target) return;
    target.innerHTML = DATA.bigs.map((big) => {
      const chapter = chaptersById[big.chapter];
      const tags = big.tags.map((tag) => `<span class="badge">${tag}</span>`).join("");
      const parts = big.parts.map((part) => `<li><b>${part.label}</b><span>${part.text}</span></li>`).join("");
      const answers = big.answer.map((section) => `
        <section class="big-answer-section">
          <h3>${section.heading}</h3>
          ${section.html}
        </section>
      `).join("");

      return `<details class="big-card" id="big-${big.id}" data-big-id="${big.id}">
        <summary class="big-summary">
          <span class="big-summary-num">0${big.number}</span>
          <span class="big-summary-main">
            <span class="big-summary-top">
              <span class="origin ${big.origin.startsWith("作业") ? "homework" : "extra"}">${big.origin}</span>
              <span class="badge">${chapter.name}</span>
              <span class="badge">${big.source}</span>
            </span>
            <h2>${big.title}</h2>
            <p>${big.summary}</p>
            <span class="big-summary-tags">${tags}</span>
          </span>
          <span class="big-summary-toggle" aria-hidden="true">＋</span>
        </summary>
        <div class="big-body">
          <p class="big-stem">${big.stem}</p>
          ${big.image ? `<figure class="big-figure"><img src="${big.image}" alt="${big.imageAlt || "题目配图"}" loading="lazy">${big.imageNote ? `<figcaption>${big.imageNote}</figcaption>` : ""}</figure>` : ""}
          <ul class="big-parts">${parts}</ul>
          ${answers}
        </div>
      </details>`;
    }).join("");
  }

  function markBigViewed(bigId) {
    if (viewed.has(bigId)) return;
    viewed.add(bigId);
    saveStore();
    updateProgressUI();
  }

  function openBigById(bigId) {
    const details = document.getElementById("big-" + bigId);
    if (!details) return;
    details.open = true;
    markBigViewed(bigId);
    window.setTimeout(() => {
      details.scrollIntoView({ behavior: "smooth", block: "start" });
    }, 80);
  }

  function syncBigOpenAllButton() {
    const button = $("#big-open-all");
    if (!button) return;
    const all = $$(".big-card");
    const allOpen = all.length > 0 && all.every((details) => details.open);
    button.textContent = allOpen ? "全部收起" : "全部展开";
  }

  /* ----------------------------------------------------------------------
     Mind maps & lightbox
     ---------------------------------------------------------------------- */
  function appMapMarkup() {
    return `<div class="app-map">
      <div class="app-layer"><b>APP</b><div class="app-chips"><span>HTTP</span><span>DNS</span><span>FTP</span><span>SMTP</span><span>POP3</span><span>IMAP</span><span>DHCP</span></div></div>
      <div class="app-arrow">↓ 交给运输层</div>
      <div class="app-layer"><b>L4</b><div class="app-chips"><span>TCP：HTTP / FTP / SMTP / POP3</span><span>UDP：DNS / DHCP</span></div></div>
      <div class="app-arrow">↓ 交给网络层</div>
      <div class="app-layer"><b>L3</b><div class="app-chips"><span>IP</span><span>ICMP</span><span>ARP</span></div></div>
      <div class="app-arrow">↓ 交给链路层</div>
      <div class="app-layer"><b>L2</b><div class="app-chips"><span>以太网帧</span><span>MAC</span><span>交换机</span></div></div>
    </div>`;
  }

  function renderMaps() {
    const target = $("#maps-grid");
    if (!target) return;
    target.innerHTML = DATA.mindmaps.map((map) => {
      if (map.app) {
        return `<article class="map-card application">
          <div class="map-card-head">
            <div><h2>${map.title}</h2><p>${map.desc}</p></div>
          </div>
          <div class="map-thumb">${appMapMarkup()}</div>
          <div class="map-foot">
            <div class="map-must">${map.must.map((item) => `<span>${item}</span>`).join("")}</div>
            <a class="map-pdf" href="#/cheat">看协议速查 ↗</a>
          </div>
        </article>`;
      }
      return `<article class="map-card">
        <div class="map-card-head">
          <div><h2>${map.title}</h2><p>${map.desc}</p></div>
        </div>
        <button class="map-thumb" type="button" data-map-id="${map.id}" aria-label="放大查看${map.title}思维导图">
          <img src="${map.image}" alt="${map.title}思维导图" loading="lazy">
        </button>
        <div class="map-foot">
          <div class="map-must">${map.must.map((item) => `<span>${item}</span>`).join("")}</div>
          <a class="map-pdf" href="${map.pdf}" target="_blank" rel="noopener">下载 PDF ↗</a>
        </div>
      </article>`;
    }).join("");
  }

  function openLightbox(mapId) {
    const map = DATA.mindmaps.find((item) => item.id === mapId);
    if (!map || !map.image) return;
    const lightbox = $("#lightbox");
    const image = $("#lightbox-image");
    const title = $("#lightbox-title");
    const pdf = $("#lightbox-pdf");
    if (!lightbox || !image) return;
    lastLightboxFocus = document.activeElement;
    image.src = map.image;
    image.alt = map.title + "思维导图";
    title.textContent = map.title;
    pdf.href = map.pdf;
    lightbox.hidden = false;
    document.body.classList.add("no-scroll");
    const close = $("[data-close-lightbox]", lightbox);
    if (close) close.focus();
  }

  function closeLightbox() {
    const lightbox = $("#lightbox");
    if (!lightbox || lightbox.hidden) return;
    lightbox.hidden = true;
    document.body.classList.remove("no-scroll");
    const image = $("#lightbox-image");
    if (image) image.src = "";
    if (lastLightboxFocus && typeof lastLightboxFocus.focus === "function") {
      lastLightboxFocus.focus();
    }
  }

  /* ----------------------------------------------------------------------
     Labs
     ---------------------------------------------------------------------- */
  function renderLabs() {
    const target = $("#lab-grid");
    if (!target) return;
    target.innerHTML = DATA.labs.map((lab) => `
      <article class="lab-card">
        <div class="lab-card-head">
          <h3>${lab.title}</h3>
          <span class="lab-tag ${lab.tag}">${lab.tag}</span>
        </div>
        <p class="lab-goal">${lab.goal}</p>
        <ul>${lab.steps.map((step) => `<li>${step}</li>`).join("")}</ul>
        <p class="lab-exam"><b>考法｜</b>${lab.exam}</p>
      </article>
    `).join("");
  }

  /* ----------------------------------------------------------------------
     Cheat sheet
     ---------------------------------------------------------------------- */
  function renderCheats() {
    const target = $("#cheat-grid");
    if (!target) return;
    target.innerHTML = DATA.cheats.map((section) => {
      const items = section.items.map(([label, value, note]) => `
        <div class="cheat-item">
          <div class="cheat-label">${label}</div>
          <div class="cheat-value">${value}</div>
          <div class="cheat-note">${note}</div>
        </div>
      `).join("");
      return `<section class="cheat-card">
        <div class="cheat-card-head">
          <span class="cheat-num">${section.icon}</span>
          <h2>${section.title}</h2>
        </div>
        ${items}
      </section>`;
    }).join("");
  }

  /* ----------------------------------------------------------------------
     Routing
     ---------------------------------------------------------------------- */
  const PAGE_TITLES = {
    home: "计算机网络 · 期末复习站",
    focus: "老师重点 · 计算机网络",
    courseware: "课件精华 · 计算机网络",
    quiz: "25 道选择 · 计算机网络",
    big: "5 道大题 · 计算机网络",
    maps: "思维导图 · 计算机网络",
    lab: "实验专题 · 计算机网络",
    cheat: "速查表 · 计算机网络"
  };

  function closeMobileNav() {
    const nav = $("#mobile-nav");
    const toggle = $("#nav-toggle");
    if (!nav) return;
    nav.classList.remove("open");
    if (toggle) {
      toggle.setAttribute("aria-expanded", "false");
      toggle.setAttribute("aria-label", "打开导航");
      toggle.textContent = "☰";
    }
  }

  function switchPage(page) {
    if (!PAGE_TITLES[page]) page = "home";
    currentPage = page;
    $$(".page").forEach((section) => section.classList.toggle("active", section.id === "page-" + page));
    $$(".main-nav a").forEach((link) => {
      if (link.dataset.nav === page) link.setAttribute("aria-current", "page");
      else link.removeAttribute("aria-current");
    });
    document.title = PAGE_TITLES[page];
    closeMobileNav();
    window.scrollTo({ top: 0, behavior: "auto" });
  }

  function routeFromHash() {
    const raw = window.location.hash.replace(/^#\/?/, "") || "home";
    const parts = raw.split("/");
    const page = PAGE_TITLES[parts[0]] ? parts[0] : "home";
    const param = parts[1] || "";
    switchPage(page);
    if (page === "big") {
      syncBigOpenAllButton();
      if (param) openBigById(param);
    }
    if (page === "quiz") {
      renderQuiz();
    }
    if (page === "home") {
      updateProgressUI();
    }
  }

  function initRouting() {
    if (!window.location.hash) {
      history.replaceState(null, "", "#/home");
    }
    routeFromHash();
    window.addEventListener("hashchange", routeFromHash);
  }

  /* ----------------------------------------------------------------------
     Event wiring
     ---------------------------------------------------------------------- */
  function initEvents() {
    /* mobile nav */
    const navToggle = $("#nav-toggle");
    const mobileNav = $("#mobile-nav");
    if (navToggle && mobileNav) {
      navToggle.addEventListener("click", () => {
        const open = mobileNav.classList.toggle("open");
        navToggle.setAttribute("aria-expanded", String(open));
        navToggle.setAttribute("aria-label", open ? "关闭导航" : "打开导航");
        navToggle.textContent = open ? "✕" : "☰";
      });
      mobileNav.addEventListener("click", (event) => {
        if (event.target.closest("a")) closeMobileNav();
      });
    }

    /* quiz filters */
    const filters = $("#quiz-filters");
    if (filters) {
      filters.addEventListener("click", (event) => {
        const button = event.target.closest("[data-filter]");
        if (!button) return;
        store.filter = button.dataset.filter;
        store.wrongOnly = false;
        store.current = 0;
        saveStore();
        renderQuiz();
      });
    }

    /* quiz options / retry / clear filters */
    const stage = $("#quiz-stage");
    if (stage) {
      stage.addEventListener("click", (event) => {
        const option = event.target.closest("[data-choice]");
        if (option) {
          const list = visibleQuestions();
          const question = list[store.current];
          if (question && !store.answers[question.id]) {
            recordAnswer(question, option.dataset.choice);
          }
          return;
        }
        const retry = event.target.closest("[data-retry]");
        if (retry) {
          const question = DATA.mc.find((item) => item.id === retry.dataset.retry);
          if (question) retryQuestion(question);
          return;
        }
        if (event.target.closest("[data-clear-filters]")) {
          store.filter = "all";
          store.wrongOnly = false;
          store.current = 0;
          saveStore();
          renderQuiz();
        }
      });
    }

    const prev = $("#quiz-prev");
    const next = $("#quiz-next");
    if (prev) prev.addEventListener("click", () => moveQuestion(-1));
    if (next) next.addEventListener("click", () => moveQuestion(1));

    const wrongOnly = $("#quiz-wrong-only");
    if (wrongOnly) {
      wrongOnly.addEventListener("click", () => {
        store.wrongOnly = !store.wrongOnly;
        store.current = 0;
        saveStore();
        renderQuiz();
      });
    }

    const reset = $("#quiz-reset");
    if (reset) {
      reset.addEventListener("click", () => {
        if (!window.confirm("确定清空 25 道题的答题记录吗？错题也会一起清空。")) return;
        store.answers = {};
        store.filter = "all";
        store.wrongOnly = false;
        store.current = 0;
        saveStore();
        updateProgressUI();
        renderQuiz();
        showToast("答题记录已清空");
      });
    }

    const answerGrid = $("#answer-grid");
    if (answerGrid) {
      answerGrid.addEventListener("click", (event) => {
        const cell = event.target.closest("[data-answer-id]");
        if (!cell) return;
        const question = DATA.mc.find((item) => item.id === cell.dataset.answerId);
        if (!question) return;
        store.filter = "all";
        store.wrongOnly = false;
        store.current = DATA.mc.indexOf(question);
        saveStore();
        renderQuiz();
      });
    }

    /* big details */
    document.addEventListener("toggle", (event) => {
      const details = event.target;
      if (!(details instanceof HTMLDetailsElement) || !details.dataset.bigId) return;
      if (details.open) markBigViewed(details.dataset.bigId);
      syncBigOpenAllButton();
    }, true);

    const bigOpenAll = $("#big-open-all");
    if (bigOpenAll) {
      bigOpenAll.addEventListener("click", () => {
        const all = $$(".big-card");
        const allOpen = all.length > 0 && all.every((details) => details.open);
        all.forEach((details) => {
          details.open = !allOpen;
          if (!allOpen) markBigViewed(details.dataset.bigId);
        });
        syncBigOpenAllButton();
      });
    }

    /* maps lightbox */
    const mapsGrid = $("#maps-grid");
    if (mapsGrid) {
      mapsGrid.addEventListener("click", (event) => {
        const button = event.target.closest("[data-map-id]");
        if (button) openLightbox(button.dataset.mapId);
      });
    }
    const lightbox = $("#lightbox");
    if (lightbox) {
      lightbox.addEventListener("click", (event) => {
        if (event.target.closest("[data-close-lightbox]")) closeLightbox();
      });
      lightbox.addEventListener("keydown", (event) => {
        if (event.key === "Escape") closeLightbox();
      });
    }

    /* keyboard shortcuts */
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        closeLightbox();
        closeMobileNav();
        return;
      }
      if (currentPage !== "quiz") return;
      if (document.body.classList.contains("no-scroll")) return;
      const target = event.target;
      if (target && (target.tagName === "INPUT" || target.tagName === "TEXTAREA" || target.isContentEditable)) return;
      if (event.key === "ArrowLeft") {
        event.preventDefault();
        moveQuestion(-1);
      } else if (event.key === "ArrowRight") {
        event.preventDefault();
        moveQuestion(1);
      }
    });
  }

  /* ----------------------------------------------------------------------
     Init
     ---------------------------------------------------------------------- */
  function init() {
    renderHomeBigList();
    renderHomeQuotes();
    renderHomeBigs();
    renderChapterBars();
    renderFocus();
    renderCourseware();
    renderBigs();
    renderMaps();
    renderLabs();
    renderCheats();
    renderQuiz();
    updateProgressUI();
    initEvents();
    initRouting();
    syncBigOpenAllButton();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
