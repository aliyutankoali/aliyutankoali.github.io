<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Dr. Aliyu Tanko Ali — Academic Homepage</title>
  <meta name="description" content="Academic portfolio of Dr. Aliyu Tanko Ali — Postdoctoral Researcher at the Institute for Software Engineering and Programming Languages (ISP), University of Lübeck." />

  <!-- Google Fonts: Inter (UI & Body), Merriweather (Headings), JetBrains Mono (Markdown Editor & Code) -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&family=Merriweather:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet" />

  <!-- Tailwind CSS via CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            sans: ['Inter', 'system-ui', 'sans-serif'],
            serif: ['Merriweather', 'Georgia', 'serif'],
            mono: ['JetBrains Mono', 'monospace'],
          },
          colors: {
            academic: {
              navy: '#0F172A',
              indigo: '#1E3A8A',
              teal: '#0D9488',
              slateBg: '#F4F6F9',
            }
          }
        }
      }
    };
  </script>

  <!-- Font Awesome Icons -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css" />

  <!-- Marked.js for clean Markdown -> HTML rendering -->
  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>

  <style>
    body { font-family: 'Inter', sans-serif; }
    h1, h2, .font-academic-serif { font-family: 'Merriweather', Georgia, serif; }

    /* Styled Markdown Typography inside rendered cards */
    .md-prose p {
      margin-bottom: 0.85rem;
      line-height: 1.72;
      font-size: 0.94rem;
    }
    .md-prose p:last-child { margin-bottom: 0; }
    .md-prose ul {
      list-style-type: none;
      padding-left: 0;
      margin-top: 0.5rem;
      margin-bottom: 0.75rem;
    }
    .md-prose ul li {
      position: relative;
      padding-left: 1.35rem;
      margin-bottom: 0.65rem;
      line-height: 1.65;
      font-size: 0.93rem;
    }
    .md-prose ul li::before {
      content: "";
      position: absolute;
      left: 0.15rem;
      top: 0.62rem;
      width: 0.42rem;
      height: 0.42rem;
      border-radius: 9999px;
      background-color: #0D9488;
    }
    .md-prose ol {
      list-style-type: decimal;
      padding-left: 1.4rem;
      margin-top: 0.5rem;
      margin-bottom: 0.75rem;
    }
    .md-prose ol li {
      margin-bottom: 0.55rem;
      line-height: 1.65;
      font-size: 0.93rem;
    }
    .md-prose a {
      color: #1E3A8A;
      text-decoration: underline;
      text-underline-offset: 2px;
      font-weight: 500;
    }
    .dark .md-prose a { color: #2DD4BF; }
    .md-prose strong { font-weight: 600; color: #0F172A; }
    .dark .md-prose strong { color: #F8FAFC; }
    .md-prose h3 {
      font-family: 'Inter', sans-serif;
      font-size: 1.02rem;
      font-weight: 700;
      margin-top: 1.25rem;
      margin-bottom: 0.45rem;
      color: #0F172A;
    }
    .dark .md-prose h3 { color: #F1F5F9; }
    .md-prose h3:first-child { margin-top: 0; }
    .md-prose blockquote {
      border-left: 3px solid #0D9488;
      background-color: rgba(13, 148, 136, 0.06);
      padding: 0.65rem 1rem;
      border-radius: 0 0.5rem 0.5rem 0;
      margin: 0.85rem 0;
      font-size: 0.9rem;
    }
    .md-prose code {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.82rem;
      background-color: rgba(15, 23, 42, 0.06);
      padding: 0.15rem 0.4rem;
      border-radius: 0.3rem;
    }
    .dark .md-prose code { background-color: rgba(255, 255, 255, 0.08); }

    @keyframes fadeSlideUp {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }
    .toast-animate { animation: fadeSlideUp 0.25s ease-out forwards; }

    /* Hide scrollbars on horizontal mobile tab bar while preserving touch scroll */
    .no-scrollbar::-webkit-scrollbar { display: none; }
    .no-scrollbar { -ms-overflow-style: none; scrollbar-width: none; }
  </style>
</head>
<body class="bg-[#F4F6F9] text-slate-800 dark:bg-slate-950 dark:text-slate-200 transition-colors duration-200 min-h-screen flex flex-col">

  <!-- =====================================================================
       TOP NAVIGATION HEADER & MULTI-TAB BAR
       ===================================================================== -->
  <header class="sticky top-0 z-40 bg-[#0F172A] text-white shadow-md border-b border-slate-800">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex items-center justify-between h-16">
        <button onclick="switchTab('all')" class="text-left flex items-center gap-3 group focus:outline-none">
          <span class="w-9 h-9 rounded-lg bg-gradient-to-br from-[#1E3A8A] to-[#0D9488] flex items-center justify-center font-serif font-bold text-sm text-white shadow-sm group-hover:scale-105 transition-transform">
            AA
          </span>
          <div>
            <span class="font-serif font-bold text-base sm:text-lg tracking-tight text-white block leading-tight">
              Dr. Aliyu Tanko Ali
            </span>
            <span class="text-[11px] text-slate-400 hidden sm:block">
              Postdoctoral Researcher · ISP, University of Lübeck
            </span>
          </div>
        </button>

        <!-- Desktop Tab Navigation -->
        <nav id="desktop-tab-nav" class="hidden xl:flex items-center space-x-1" aria-label="Academic Sections">
          <button data-tab="all" onclick="switchTab('all')" class="nav-tab-btn px-2.5 py-1.5 rounded-lg text-xs font-semibold transition-colors">All</button>
          <button data-tab="about" onclick="switchTab('about')" class="nav-tab-btn px-2.5 py-1.5 rounded-lg text-xs font-semibold transition-colors">About</button>
          <button data-tab="research" onclick="switchTab('research')" class="nav-tab-btn px-2.5 py-1.5 rounded-lg text-xs font-semibold transition-colors">Research</button>
          <button data-tab="projects" onclick="switchTab('projects')" class="nav-tab-btn px-2.5 py-1.5 rounded-lg text-xs font-semibold transition-colors">Projects</button>
          <button data-tab="publications" onclick="switchTab('publications')" class="nav-tab-btn px-2.5 py-1.5 rounded-lg text-xs font-semibold transition-colors">Publications</button>
          <button data-tab="teaching" onclick="switchTab('teaching')" class="nav-tab-btn px-2.5 py-1.5 rounded-lg text-xs font-semibold transition-colors">Teaching</button>
          <button data-tab="service" onclick="switchTab('service')" class="nav-tab-btn px-2.5 py-1.5 rounded-lg text-xs font-semibold transition-colors">Service</button>
          <button data-tab="cv" onclick="switchTab('cv')" class="nav-tab-btn px-2.5 py-1.5 rounded-lg text-xs font-semibold transition-colors">Education &amp; CV</button>
        </nav>

        <!-- Right Controls -->
        <div class="flex items-center gap-2">
          <button onclick="openMarkdownDrawer()" class="px-3 py-2 rounded-lg bg-[#0D9488] hover:bg-teal-600 text-white text-xs font-semibold flex items-center gap-1.5 shadow-sm transition-colors" title="Edit content.md in Markdown">
            <i class="fa-brands fa-markdown text-sm"></i>
            <span class="hidden sm:inline">Edit Markdown</span>
          </button>
          <button id="theme-toggle" aria-label="Toggle Dark Mode" title="Toggle Light / Dark Theme" class="p-2.5 rounded-lg bg-slate-800/90 hover:bg-slate-700 text-slate-200 transition-colors border border-slate-700">
            <i id="theme-icon" class="fa-solid fa-moon text-sm"></i>
          </button>
        </div>
      </div>

      <!-- Compact Scrollable Tab Bar for Mobile / Tablet / Laptop Screens -->
      <nav id="mobile-tab-nav" class="xl:hidden flex items-center gap-1.5 overflow-x-auto no-scrollbar pb-2.5 pt-0.5" aria-label="Academic Sections Mobile">
        <button data-tab="all" onclick="switchTab('all')" class="nav-tab-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-semibold transition-colors">All</button>
        <button data-tab="about" onclick="switchTab('about')" class="nav-tab-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-semibold transition-colors">About</button>
        <button data-tab="research" onclick="switchTab('research')" class="nav-tab-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-semibold transition-colors">Research</button>
        <button data-tab="projects" onclick="switchTab('projects')" class="nav-tab-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-semibold transition-colors">Projects</button>
        <button data-tab="publications" onclick="switchTab('publications')" class="nav-tab-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-semibold transition-colors">Publications</button>
        <button data-tab="teaching" onclick="switchTab('teaching')" class="nav-tab-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-semibold transition-colors">Teaching</button>
        <button data-tab="service" onclick="switchTab('service')" class="nav-tab-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-semibold transition-colors">Service</button>
        <button data-tab="cv" onclick="switchTab('cv')" class="nav-tab-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-semibold transition-colors">Education &amp; CV</button>
      </nav>
    </div>
  </header>

  <div class="bg-gradient-to-r from-[#0F172A] via-[#1E3A8A] to-[#0D9488] h-1.5 w-full"></div>

  <!-- =====================================================================
       MAIN TWO-COLUMN ACADEMIC LAYOUT (Sidebar + Markdown Content Sections)
       ===================================================================== -->
  <div class="flex-grow max-w-6xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-10">
    <div class="flex flex-col lg:flex-row gap-8 items-start">

      <!-- LEFT STICKY SIDEBAR: Portrait, Contact, DBLP Badge & Quick Jump -->
      <aside class="w-full lg:w-72 flex-shrink-0 lg:sticky lg:top-24 space-y-5">
        <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/90 dark:border-slate-800 shadow-sm p-6 flex flex-col items-center lg:items-start text-center lg:text-left">
          <!-- Portrait Container -->
          <div class="relative group mx-auto lg:mx-0">
            <img
              id="profile-photo-img"
              src="profile.jpg"
              onerror="this.style.display='none'; document.getElementById('profile-photo-fallback').classList.remove('hidden');"
              alt="Portrait of Dr. Aliyu Tanko Ali"
              class="w-40 h-40 sm:w-44 sm:h-44 rounded-2xl object-cover shadow-md border-2 border-slate-100 dark:border-slate-700"
            />
            <div id="profile-photo-fallback" class="hidden w-40 h-40 sm:w-44 sm:h-44 rounded-2xl bg-gradient-to-br from-[#0F172A] via-[#1E3A8A] to-[#0D9488] flex flex-col items-center justify-center text-white shadow-md border-2 border-slate-100 dark:border-slate-700 p-4 text-center">
              <span class="font-serif font-bold text-3xl tracking-wider">ATA</span>
              <span class="text-[11px] text-slate-200 mt-1.5 leading-tight">Save portrait as <code class="bg-white/15 px-1 rounded">profile.jpg</code> in repo</span>
            </div>

            <label for="photo-upload-input" title="Preview your portrait photo here (save as profile.jpg in GitHub)" class="cursor-pointer absolute top-2 right-2 bg-slate-900/80 hover:bg-[#1E3A8A] text-white text-[11px] font-medium px-2.5 py-1 rounded-lg shadow opacity-90 hover:opacity-100 transition-all flex items-center gap-1.5">
              <i class="fa-solid fa-camera"></i>
              <span>Photo</span>
            </label>
            <input id="photo-upload-input" type="file" accept="image/*" class="hidden" onchange="previewProfilePhoto(event)" />

            <span class="absolute -bottom-2 -right-2 bg-[#0D9488] text-white text-[11px] font-semibold px-2.5 py-0.5 rounded-full shadow">
              Univ. of Lübeck
            </span>
          </div>

          <h1 class="text-xl font-bold text-slate-900 dark:text-white mt-5 leading-snug">
            Dr. Aliyu Tanko Ali
          </h1>
          <p class="text-xs sm:text-sm font-medium text-[#1E3A8A] dark:text-teal-400 mt-0.5">
            Postdoctoral Researcher
          </p>
          <p class="text-xs text-slate-500 dark:text-slate-400 leading-relaxed mt-0.5">
            Institute for Software Engineering and Programming Languages (ISP)<br/>
            University of Lübeck, Germany
          </p>

          <!-- Contact Details -->
          <div class="mt-5 w-full space-y-2 text-xs">
            <button onclick="copyEmail('aliyutnk@gmail.com')" class="w-full flex items-center justify-center lg:justify-start gap-2.5 px-3 py-2 rounded-lg bg-slate-100 hover:bg-slate-200/80 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-200 font-medium transition-colors" title="Click to copy email">
              <i class="fa-solid fa-envelope text-[#1E3A8A] dark:text-teal-400"></i>
              <span class="truncate">aliyutnk@gmail.com</span>
            </button>

            <div class="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/50 text-slate-600 dark:text-slate-300 space-y-2 text-left border border-slate-100 dark:border-slate-800">
              <div class="flex items-start gap-2">
                <i class="fa-solid fa-building-columns text-[#0D9488] mt-0.5"></i>
                <span>ISP, Ratzeburger Allee 160, 23562 Lübeck</span>
              </div>
              <div class="flex items-start gap-2">
                <i class="fa-solid fa-location-dot text-[#0D9488] mt-0.5"></i>
                <span>Kleiststraße 1, 23566 Lübeck, Germany</span>
              </div>
              <div class="flex items-center gap-2">
                <i class="fa-solid fa-mobile-screen text-[#1E3A8A] dark:text-teal-400"></i>
                <span>+49-1575-4050447</span>
              </div>
              <div class="flex items-center gap-2">
                <i class="fa-solid fa-phone text-slate-400"></i>
                <span>+421-919 211 692</span>
              </div>
            </div>

            <!-- Academic Profile Badges -->
            <div class="grid grid-cols-2 gap-2 pt-1">
              <a href="https://dblp.org/pid/260/5694.html" target="_blank" rel="noopener" class="flex items-center justify-center gap-1.5 px-2.5 py-2 rounded-lg border border-[#1E3A8A]/40 bg-indigo-50/70 dark:bg-indigo-950/40 dark:border-teal-500/40 hover:border-[#1E3A8A] text-xs font-semibold text-[#1E3A8A] dark:text-teal-300 transition-colors">
                <i class="fa-solid fa-book-open"></i> DBLP
              </a>
              <a href="https://www.isp.uni-luebeck.de" target="_blank" rel="noopener" class="flex items-center justify-center gap-1.5 px-2.5 py-2 rounded-lg border border-slate-200 dark:border-slate-700 hover:border-[#1E3A8A] dark:hover:border-teal-400 text-xs font-medium text-slate-700 dark:text-slate-300 transition-colors">
                <i class="fa-solid fa-university text-[#0D9488]"></i> ISP Lübeck
              </a>
              <a href="https://scholar.google.com" target="_blank" rel="noopener" class="flex items-center justify-center gap-1.5 px-2.5 py-2 rounded-lg border border-slate-200 dark:border-slate-700 hover:border-[#1E3A8A] dark:hover:border-teal-400 text-xs font-medium text-slate-700 dark:text-slate-300 transition-colors">
                <i class="fa-solid fa-graduation-cap text-[#1E3A8A] dark:text-teal-400"></i> Scholar
              </a>
              <a href="https://orcid.org" target="_blank" rel="noopener" class="flex items-center justify-center gap-1.5 px-2.5 py-2 rounded-lg border border-slate-200 dark:border-slate-700 hover:border-[#1E3A8A] dark:hover:border-teal-400 text-xs font-medium text-slate-700 dark:text-slate-300 transition-colors">
                <i class="fa-brands fa-orcid text-[#0D9488]"></i> ORCID
              </a>
            </div>
          </div>
        </div>

        <!-- Markdown Source Indicator Card -->
        <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/90 dark:border-slate-800 shadow-sm p-4 text-xs space-y-2.5">
          <div class="flex items-center justify-between">
            <span class="font-bold text-slate-800 dark:text-slate-200 flex items-center gap-1.5">
              <i class="fa-brands fa-markdown text-[#0D9488] text-sm"></i> Markdown Driven
            </span>
            <span id="md-source-status" class="px-2 py-0.5 rounded-full text-[10px] font-semibold bg-teal-50 dark:bg-teal-950 text-[#0D9488] dark:text-teal-300">
              content.md ready
            </span>
          </div>
          <p class="text-slate-500 dark:text-slate-400 leading-relaxed">
            Edit <code class="font-mono text-slate-700 dark:text-slate-300">content.md</code> directly on GitHub or click below to edit &amp; download.
          </p>
          <button onclick="openMarkdownDrawer()" class="w-full py-2 px-3 rounded-lg bg-slate-100 hover:bg-[#1E3A8A] hover:text-white dark:bg-slate-800 dark:hover:bg-teal-700 text-slate-700 dark:text-slate-200 font-semibold transition-colors flex items-center justify-center gap-1.5">
            <i class="fa-solid fa-pen-to-square"></i> Edit &amp; Download content.md
          </button>
        </div>
      </aside>

      <!-- RIGHT MAIN COLUMN: Markdown Sections + Live DBLP Publications -->
      <main id="markdown-sections-container" class="flex-1 min-w-0 space-y-7">
        <!-- Rendered dynamically from content.md -->
      </main>

    </div>
  </div>

  <!-- =====================================================================
       FOOTER
       ===================================================================== -->
  <footer class="bg-white dark:bg-slate-900 border-t border-slate-200 dark:border-slate-800 mt-12">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-500 dark:text-slate-400">
      <div>
        &copy; <span id="current-year"></span> Dr. Aliyu Tanko Ali · University of Lübeck, Germany.
      </div>
      <div class="flex flex-wrap items-center gap-3 sm:gap-4">
        <span>Powered by Markdown (<code class="font-mono">content.md</code>) &amp; <a href="https://pages.github.com" target="_blank" rel="noopener" class="underline hover:text-slate-800 dark:hover:text-slate-200">GitHub Pages</a></span>
        <span>·</span>
        <a href="https://dblp.org/pid/260/5694.html" target="_blank" rel="noopener" class="underline hover:text-slate-800 dark:hover:text-slate-200">DBLP</a>
        <span>·</span>
        <button onclick="openMarkdownDrawer()" class="text-[#1E3A8A] dark:text-teal-400 font-semibold hover:underline">
          Edit content.md
        </button>
      </div>
    </div>
  </footer>

  <!-- =====================================================================
       COLLAPSIBLE MARKDOWN EDITOR & DOWNLOADER DRAWER
       ===================================================================== -->
  <div id="markdown-drawer" class="hidden fixed inset-0 z-50 bg-slate-950/70 backdrop-blur-xs flex items-center justify-center p-3 sm:p-6">
    <div class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700 rounded-2xl max-w-4xl w-full h-[88vh] flex flex-col shadow-2xl overflow-hidden">
      <!-- Drawer Header -->
      <div class="px-6 py-4 bg-[#0F172A] text-white flex items-center justify-between">
        <div>
          <h3 class="text-base sm:text-lg font-bold flex items-center gap-2">
            <i class="fa-brands fa-markdown text-[#2DD4BF] text-xl"></i>
            Pure Markdown Editor (<code class="text-sm font-mono text-teal-300">content.md</code>)
          </h3>
          <p class="text-xs text-slate-300 mt-0.5">
            Update your bio, news, papers, teaching, or service in plain Markdown. Click <strong>Download content.md</strong> to upload to GitHub.
          </p>
        </div>
        <button onclick="closeMarkdownDrawer()" class="p-2 rounded-lg text-slate-300 hover:text-white hover:bg-white/10" aria-label="Close Markdown Editor">
          <i class="fa-solid fa-xmark text-base"></i>
        </button>
      </div>

      <!-- Quick Markdown Formatting Toolbar -->
      <div class="px-6 py-2.5 bg-slate-100 dark:bg-slate-950 border-b border-slate-200 dark:border-slate-800 flex flex-wrap items-center gap-2 text-xs">
        <span class="text-slate-500 dark:text-slate-400 font-medium mr-1">Insert:</span>
        <button onclick="insertMarkdownSnippet('\n- **Dec 2026:** New announcement or paper update.\n')" class="px-2.5 py-1 rounded bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:border-[#0D9488] font-medium">+ News Bullet</button>
        <button onclick="insertMarkdownSnippet('\n### Project Title (2025 – Present)\n- **Role & Focus:** Description of objectives, methods, and outcomes.\n')" class="px-2.5 py-1 rounded bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:border-[#0D9488] font-medium">+ Project Block</button>
        <button onclick="insertMarkdownSnippet('\n- **Course / Thesis Title** — *University of Lübeck*, Semester 2026.\n')" class="px-2.5 py-1 rounded bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:border-[#0D9488] font-medium">+ Teaching Item</button>
        <button onclick="insertMarkdownSnippet('\n- **Conference / Workshop Name (PC Member):** 2025, 2026\n')" class="px-2.5 py-1 rounded bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:border-[#0D9488] font-medium">+ PC Service</button>
        <button onclick="resetMarkdownToDefault()" class="ml-auto px-2.5 py-1 rounded text-slate-500 hover:text-rose-600 font-medium">Reset to Default</button>
      </div>

      <!-- Markdown Textarea -->
      <div class="flex-1 p-4 sm:p-6 bg-slate-50 dark:bg-slate-950 overflow-hidden flex flex-col">
        <textarea
          id="markdown-editor-textarea"
          spellcheck="false"
          oninput="handleLiveMarkdownInput()"
          class="w-full h-full p-4 rounded-xl bg-white dark:bg-slate-900 border border-slate-300 dark:border-slate-700 font-mono text-xs sm:text-sm leading-relaxed text-slate-800 dark:text-slate-200 focus:outline-none focus:ring-2 focus:ring-[#0D9488] resize-none"
        ></textarea>
      </div>

      <!-- Drawer Footer -->
      <div class="px-6 py-4 bg-white dark:bg-slate-900 border-t border-slate-200 dark:border-slate-800 flex flex-wrap items-center justify-between gap-3">
        <span class="text-xs text-slate-500 dark:text-slate-400">
          Changes preview immediately on the page behind this window.
        </span>
        <div class="flex items-center gap-2">
          <button onclick="copyMarkdownToClipboard()" class="px-3.5 py-2 rounded-lg bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700 text-slate-800 dark:text-slate-200 text-xs font-semibold flex items-center gap-1.5">
            <i class="fa-regular fa-copy"></i> Copy Markdown
          </button>
          <button onclick="downloadContentMd()" class="px-4 py-2 rounded-lg bg-[#0D9488] hover:bg-teal-700 text-white text-xs font-semibold flex items-center gap-1.5 shadow-sm">
            <i class="fa-solid fa-download"></i> Download content.md
          </button>
          <button onclick="closeMarkdownDrawer()" class="px-4 py-2 rounded-lg bg-[#1E3A8A] hover:bg-indigo-800 text-white text-xs font-semibold">
            Done
          </button>
        </div>
      </div>
    </div>
  </div>

  <!-- =====================================================================
       BIBTEX MODAL & TOAST NOTIFICATION
       ===================================================================== -->
  <div id="bibtex-modal" class="hidden fixed inset-0 z-50 bg-slate-950/60 backdrop-blur-xs flex items-center justify-center p-4">
    <div class="bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700 rounded-2xl max-w-xl w-full p-6 shadow-xl space-y-4">
      <div class="flex items-center justify-between">
        <h3 class="text-base font-bold text-slate-900 dark:text-white flex items-center gap-2">
          <i class="fa-solid fa-quote-right text-[#0D9488]"></i> BibTeX Citation
        </h3>
        <button onclick="closeBibtexModal()" class="p-1.5 rounded-lg text-slate-400 hover:text-slate-700 dark:hover:text-slate-200">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>
      <pre id="bibtex-content" class="p-4 rounded-xl bg-slate-100 dark:bg-slate-950 text-xs font-mono text-slate-800 dark:text-slate-200 overflow-x-auto whitespace-pre-wrap border border-slate-200 dark:border-slate-800"></pre>
      <div class="flex justify-end gap-2">
        <button onclick="copyBibtex()" class="px-4 py-2 rounded-lg bg-[#1E3A8A] hover:bg-indigo-800 text-white text-xs font-semibold flex items-center gap-2 transition-colors">
          <i class="fa-regular fa-copy"></i> Copy BibTeX
        </button>
        <button onclick="closeBibtexModal()" class="px-4 py-2 rounded-lg bg-slate-200 dark:bg-slate-800 text-slate-700 dark:text-slate-200 text-xs font-semibold">
          Close
        </button>
      </div>
    </div>
  </div>

  <div id="toast-box" class="hidden fixed bottom-5 right-5 z-50 bg-[#0F172A] text-white text-xs font-medium px-4 py-3 rounded-xl shadow-lg border border-slate-700 flex items-center gap-2.5 toast-animate">
    <i class="fa-solid fa-circle-check text-[#2DD4BF]"></i>
    <span id="toast-message">Updated!</span>
  </div>

  <!-- =====================================================================
       MARKDOWN PARSER, TAB CONTROLLER & DBLP SYNC ENGINE
       ===================================================================== -->
  <script>
    // Default Markdown content populated from Dr. Aliyu Tanko Ali's CV, ISP Lübeck profile, and DBLP record
    const DEFAULT_CONTENT_MD = `## About

I am a **Postdoctoral Researcher** at the **Institute for Software Engineering and Programming Languages (ISP)**, **University of Lübeck, Germany** (since July 2022). Prior to joining ISP Lübeck, I earned my **Ph.D. in Computer Science** from the Faculty of Mathematics, Physics and Informatics (FMFI), **Comenius University in Bratislava, Slovak Republic** (2017–2022), supervised by Prof. Damas P. Gruska, with a doctoral dissertation titled *"Security of Software and Hardware Systems – Formal Approach"*.

My work bridges **formal verification and cybersecurity** with **intelligent multi-agent simulation, cognitive modeling, and energy informatics**—developing rigorous models that make both critical software/hardware systems and cyber-physical energy-mobility infrastructures provably secure, resilient, and sustainable.

### Recent News & Highlights
- **2026:** Co-authored new work on **3D passenger flow optimization in mobility hubs**, **cognitive modeling of agents integrating emotions, goals, and needs**, and **accelerating multi-agent simulations via abstraction** (*PAAMS 2026*, *Automation 2026*).
- **2025:** Published multiple papers on **Supervised Attack Trees**, **Reversible Attack Trees**, **SMT-based attack time/cost analysis**, **diagnosability of attack trees**, **digital twins for mobility-energy coupling**, and **Vehicle-to-Grid (V2G) intelligent energy regulation** (*NordSec 2025*, *SecITC 2025*, *EUMAS 2025*, *IFIP WISE 2025*, *EUROCON 2025*, *KI 2025*).
- **July 2022:** Joined the **Institute for Software Engineering and Programming Languages (ISP), University of Lübeck** as a Postdoctoral Researcher.
- **Feb. 2022:** Defended Ph.D. thesis *"Security of Software and Hardware Systems – Formal Approach"* at Comenius University in Bratislava.

> **Contact & Collaboration:** Open to research collaborations on formal security verification, attack-tree modeling, digital twins, and multi-agent simulation. Reach out via [aliyutnk@gmail.com](mailto:aliyutnk@gmail.com).

---

## Research

My research spans four interconnected pillars combining formal rigor with cyber-physical and socio-technical systems modeling:

### 1. Application of Formal Methods in Security
- **Attack Trees & Formal Extensions:** Designing formal semantics and algebraic frameworks for **Dynamic Attack Trees**, **Supervised Attack Trees**, and **Reversible Attack Trees** to model evolving multi-step cyberattacks and defensive countermeasures.
- **SMT-Based Attack Analysis:** Formulating Satisfiability Modulo Theories (SMT) encodings to compute optimal attack time, cost, and feasibility bounds across complex attack graphs.
- **Runtime Cybersecurity & Control-Flow Integrity:** Developing formal verification and runtime monitoring techniques to detect control-flow anomalies in safety- and security-critical systems.

### 2. Threat Modelling & Risk Analysis
- **Automated Attack Tree Construction:** Deriving and reducing system/network graphs into structured attack trees for scalable security evaluation.
- **Diagnosability & Incident Forensics:** Analyzing the diagnosability of attack trees to determine when observed runtime indicators uniquely identify underlying attack paths.
- **Security Education & Training:** Leveraging structured threat models and attack-tree representations to enhance cybersecurity pedagogy and practitioner training.

### 3. Energy Informatics & Smart Mobility
- **Mobility–Energy Digital Twins:** Building digital twin architectures that couple urban transport demand with renewable energy generation and grid constraints.
- **Vehicle-to-Grid (V2G) & Car-Sharing Electrification:** Evaluating bidirectional EV charging strategies and fleet electrification dynamics (including regional studies in Schleswig-Holstein) for intelligent grid regulation.

### 4. Agent-Based & Cognitive Modeling
- **Multi-Agent Simulation & Abstraction:** Developing scalable multi-agent simulation platforms and model-abstraction techniques to accelerate large-scale socio-technical simulations.
- **Cognitive Agent Architectures:** Integrating emotions, internal needs, goals, and bounded-rationality decision-making into simulated agents.
- **3D Mobility Hub Optimization:** Modeling pedestrian and passenger flows in 3D transit hubs to improve throughput, safety, and energy efficiency.

---

## Projects

### ReNuBiL Living Lab — Digital Twin for Coupling Mobility and Energy Optimization
- **Affiliation:** Institute for Software Engineering and Programming Languages (ISP), University of Lübeck
- **Focus:** Developing a modular digital twin architecture and simulation environment that couples urban mobility patterns with local energy networks to optimize sustainability, sector coupling, and infrastructure planning in Lübeck.

### Car-Sharing Electrification & Vehicle-to-Grid (V2G) Intelligent Regulation
- **Affiliation:** University of Lübeck (Energy Informatics & Mobility Research)
- **Focus:** Quantitative and simulation-based analysis of electric car-sharing fleets in Schleswig-Holstein, investigating how intelligent V2G scheduling stabilizes power grids while meeting user mobility constraints.

### Cognitive & Abstracted Multi-Agent Simulation for 3D Mobility Hubs
- **Affiliation:** University of Lübeck
- **Focus:** Designing cognitively rich agents (incorporating emotions, needs, and goal-driven deliberation) alongside abstraction methods that accelerate multi-agent execution for 3D passenger-flow optimization in complex transit hubs.

### Formal Attack Tree Analysis & Runtime Cybersecurity Framework
- **Affiliation:** University of Lübeck & Comenius University in Bratislava
- **Focus:** Formalizing Dynamic, Supervised, and Reversible Attack Trees with SMT-based time/cost resolution, graph-to-tree reduction, attack diagnosability, and control-flow anomaly detection for software and hardware systems.

### CSP Tenant Management System (Cloud Platform Engineering)
- **Affiliation:** Sysfore Technologies, Bengaluru, India (2017)
- **Focus:** Designed and implemented backend services in **C#**, **ASP.NET MVC**, **Ajax**, and **MongoDB** for automated cloud tenant provisioning and management on **Microsoft Azure**.

---

## Publications

My complete bibliography is indexed on **[DBLP (pid/260/5694)](https://dblp.org/pid/260/5694.html)** and automatically synchronized below with interactive year and topic filtering.

---

## Teaching

### University Teaching & Lab Assistance
- **Parallel Programming (Teaching Assistant)** — *Comenius University in Bratislava, FMFI* (2018 – 2022)
  - Led practical laboratory sessions and code reviews on concurrency models, thread synchronization, shared-memory parallelism, and parallel algorithm design.
- **Graph Theory (Teaching Assistant)** — *Comenius University in Bratislava, FMFI* (2018 – 2022)
  - Conducted weekly problem-solving seminars covering graph connectivity, trees, traversal algorithms, network flows, and discrete mathematical proofs.
- **Computer Science & Undergraduate Computing Labs** — *National Youth Service Corps (NYSC), Kano, Nigeria* (June 2013 – June 2014)
  - Assisted in undergraduate Computer Science instruction and organized structured programming and computing lab exercises for junior classes.

### Educational Research & Supervision
- **Security Education & Training with Attack Trees:** Co-authored peer-reviewed work (*IFIP WISE 2025*) investigating structured attack-tree methodologies for cybersecurity education and practitioner training.
- **Student Thesis & Project Supervision (University of Lübeck):** *Placeholder — Add B.Sc./M.Sc. theses or seminar topics supervised at ISP Lübeck in \`content.md\`.*

---

## Service

### Academic Reviewing & Scientific Community
- **Peer Reviewer:** Regularly reviews manuscripts for international workshops and conferences in formal methods, cybersecurity, multi-agent systems, and energy informatics.
- **Conference & Workshop Presentations:** Presented research findings at international venues including *NordSec*, *SecITC*, *EUMAS*, *PAAMS*, *IFIP WISE*, *EUROCON*, *COMPASS*, *FM Workshops*, and *RCIS*.

### Program Committee & Organizing Roles
- **Program Committee Memberships:** *[Placeholder — Add conference or workshop PC roles here in \`content.md\`]*
- **Editorial & Workshop Organization:** *[Placeholder — Add editorial board or workshop organizing roles here in \`content.md\`]*

---

## Education & CV

### Academic & Professional Experience
- **Postdoctoral Researcher** — *Institute for Software Engineering and Programming Languages (ISP), University of Lübeck, Germany* (July 2022 – Present)
  - Postdoctoral research in formal methods for security, threat modelling, energy informatics, digital twins, and multi-agent simulation.
- **Ph.D. Researcher** — *Comenius University in Bratislava, Slovak Republic* (Feb. 2018 – Feb. 2022)
  - Conducted independent research on formal approaches to software and hardware security, taught Parallel Programming and Graph Theory tutorials, and presented results at international conferences.
- **Software & Cloud Engineering Intern** — *Sysfore Technologies, Bengaluru, India* (Jan. 2017 – May 2017 · 3.5 months full-time)
  - Managed cloud tenant onboarding and deployments on **Microsoft Azure**; developed backend modules in **C#**, **ASP.NET MVC**, **Ajax**, and **MongoDB** for the *CSP Tenant Management System*.
- **National Youth Service Corps (NYSC)** — *Kano, Nigeria* (June 2013 – June 2014 · 1 year full-time)
  - Assisted in Computer Science teaching and organized lab activities for junior undergraduate classes.

### Education History
- **Ph.D. in Computer Science** — *Comenius University in Bratislava, Faculty of Mathematics, Physics and Informatics (FMFI), Slovak Republic* (Sept. 2017 – Feb. 2022)
  - Thesis: *"Security of Software and Hardware Systems – Formal Approach"*
- **Master of Science in Information Technology** — *Jain University, Jain College of Commerce and Management Studies, Bengaluru, India* (July 2015 – June 2017)
- **Bachelor of Computer Science (Networking and Security)** — *University of Derby, Faculty of Computing and Mathematics* (April 2008 – June 2012)

### Technical Skills
- **Programming & Scientific Computing:** Python, C++, C#, Julia, R Programming, SQL, HTML, XML, JSON
- **Formal Verification & Modeling:** Formal Methods, Model Checking, SMT Solving, Attack Trees, Concurrency & Parallel Programming, Agent-Based Modeling
- **Cloud & Software Stack:** Microsoft Azure, AWS, ASP.NET MVC, MongoDB, Ajax

### Languages & Certificates
- **Languages:** English (Fluent), German (Intermediate / Average), Slovak (Beginner), Russian (Beginner)
- **Certificates:** Diploma in Russian Language (*Belarusian State University, Republic of Belarus*); EFA Program (*Inti College Sarawak, Malaysia*); Computer Fundamentals (*National Research Institute for Chemical Technology, Zaria*)
`;

    // Curated fallback publication dataset from Dr. Aliyu Tanko Ali's DBLP record (pid/260/5694)
    const CURATED_PUBLICATIONS = [
      {
        title: "Accelerating Multi-Agent Simulations via Abstraction",
        authors: "Aliyu Tanko Ali, et al.",
        venue: "Advances in Practical Applications of Agents, Multi-Agent Systems, and Cognitive Mimetics (PAAMS)",
        year: "2026",
        type: "Conference",
        topic: "Multi-Agent Systems",
        url: "https://dblp.org/pid/260/5694.html",
        bibtex: `@inproceedings{ali2026abstraction,\n  author    = {Aliyu Tanko Ali},\n  title     = {Accelerating Multi-Agent Simulations via Abstraction},\n  booktitle = {PAAMS},\n  year      = {2026}\n}`
      },
      {
        title: "3D Passenger Flow Optimization in Mobility Hubs",
        authors: "Aliyu Tanko Ali, et al.",
        venue: "Automation",
        year: "2026",
        type: "Journal",
        topic: "Multi-Agent Systems",
        url: "https://dblp.org/pid/260/5694.html",
        bibtex: `@article{ali2026passenger,\n  author  = {Aliyu Tanko Ali},\n  title   = {3D Passenger Flow Optimization in Mobility Hubs},\n  journal = {Automation},\n  year    = {2026}\n}`
      },
      {
        title: "Towards Cognitive Modeling of Agents: Integrating Emotions, Goals, Needs, and Decision-Making",
        authors: "Aliyu Tanko Ali, et al.",
        venue: "CoRR / arXiv:2608.11802",
        year: "2026",
        type: "Preprint",
        topic: "Multi-Agent Systems",
        url: "https://dblp.org/pid/260/5694.html",
        bibtex: `@article{ali2026cognitive,\n  author  = {Aliyu Tanko Ali},\n  title   = {Towards Cognitive Modeling of Agents: Integrating Emotions, Goals, Needs, and Decision-Making},\n  journal = {CoRR},\n  volume  = {abs/2608.11802},\n  year    = {2026}\n}`
      },
      {
        title: "Reversible Attack Trees: Modelling and Reasoning About Dynamic Cyber Countermeasures",
        authors: "Aliyu Tanko Ali, et al.",
        venue: "Nordic Conference on Secure IT Systems (NordSec)",
        year: "2025",
        type: "Conference",
        topic: "Formal Security",
        url: "https://dblp.org/pid/260/5694.html",
        bibtex: `@inproceedings{ali2025reversible,\n  author    = {Aliyu Tanko Ali},\n  title     = {Reversible Attack Trees},\n  booktitle = {NordSec},\n  year      = {2025}\n}`
      },
      {
        title: "Supervised Attack Trees and SMT-Based Attack Time and Cost Resolution",
        authors: "Aliyu Tanko Ali, et al.",
        venue: "Innovative Security Solutions for Information Technology and Communications (SecITC)",
        year: "2025",
        type: "Conference",
        topic: "Formal Security",
        url: "https://dblp.org/pid/260/5694.html",
        bibtex: `@inproceedings{ali2025supervised,\n  author    = {Aliyu Tanko Ali},\n  title     = {Supervised Attack Trees and SMT-Based Attack Analysis},\n  booktitle = {SecITC},\n  year      = {2025}\n}`
      },
      {
        title: "Diagnosability of Attack Trees for Security Monitoring and Forensics",
        authors: "Aliyu Tanko Ali, et al.",
        venue: "European Conference on Multi-Agent Systems (EUMAS)",
        year: "2025",
        type: "Conference",
        topic: "Formal Security",
        url: "https://dblp.org/pid/260/5694.html",
        bibtex: `@inproceedings{ali2025diagnosability,\n  author    = {Aliyu Tanko Ali},\n  title     = {Diagnosability of Attack Trees},\n  booktitle = {EUMAS},\n  year      = {2025}\n}`
      },
      {
        title: "Advancing Security Education and Training Through Structured Attack Trees",
        authors: "Aliyu Tanko Ali, et al.",
        venue: "IFIP World Conference on Information Security Education (WISE)",
        year: "2025",
        type: "Conference",
        topic: "Formal Security",
        url: "https://dblp.org/pid/260/5694.html",
        bibtex: `@inproceedings{ali2025wise,\n  author    = {Aliyu Tanko Ali},\n  title     = {Advancing Security Education and Training Through Structured Attack Trees},\n  booktitle = {IFIP WISE},\n  year      = {2025}\n}`
      },
      {
        title: "Digital Twin Architecture for Coupling Mobility and Energy Optimization in ReNuBiL",
        authors: "Aliyu Tanko Ali, et al.",
        venue: "IEEE EUROCON / KI Workshops",
        year: "2025",
        type: "Conference",
        topic: "Energy & Mobility",
        url: "https://dblp.org/pid/260/5694.html",
        bibtex: `@inproceedings{ali2025renubil,\n  author    = {Aliyu Tanko Ali},\n  title     = {Digital Twin Architecture for Coupling Mobility and Energy Optimization},\n  booktitle = {IEEE EUROCON},\n  year      = {2025}\n}`
      },
      {
        title: "Car-Sharing Electrification and Vehicle-to-Grid (V2G) Intelligent Energy Regulation in Schleswig-Holstein",
        authors: "Aliyu Tanko Ali, et al.",
        venue: "Energy Informatics & Smart Grid Proceedings",
        year: "2025",
        type: "Conference",
        topic: "Energy & Mobility",
        url: "https://dblp.org/pid/260/5694.html",
        bibtex: `@inproceedings{ali2025v2g,\n  author    = {Aliyu Tanko Ali},\n  title     = {Car-Sharing Electrification and Vehicle-to-Grid Intelligent Energy Regulation},\n  booktitle = {Energy Informatics},\n  year      = {2025}\n}`
      },
      {
        title: "Graph Reduction to Attack Trees and Formal Security Analysis",
        authors: "Aliyu Tanko Ali, et al.",
        venue: "IEEE International Conference on Computer Systems and Applications / COMPASS",
        year: "2024",
        type: "Conference",
        topic: "Formal Security",
        url: "https://dblp.org/pid/260/5694.html",
        bibtex: `@inproceedings{ali2024graph,\n  author    = {Aliyu Tanko Ali},\n  title     = {Graph Reduction to Attack Trees and Formal Security Analysis},\n  booktitle = {COMPASS},\n  year      = {2024}\n}`
      },
      {
        title: "Dynamic Attack Trees and Formal Verification of Runtime Control-Flow Anomalies",
        authors: "Aliyu Tanko Ali, et al.",
        venue: "Formal Methods Workshops (FMDT@FM) & EUMAS",
        year: "2023",
        type: "Workshop",
        topic: "Formal Security",
        url: "https://dblp.org/pid/260/5694.html",
        bibtex: `@inproceedings{ali2023dynamic,\n  author    = {Aliyu Tanko Ali},\n  title     = {Dynamic Attack Trees and Formal Verification of Runtime Control-Flow Anomalies},\n  booktitle = {FMDT@FM},\n  year      = {2023}\n}`
      },
      {
        title: "Formal Modeling of Security Properties in Software and Hardware Systems",
        authors: "Aliyu Tanko Ali, Damas P. Gruska",
        venue: "International Conference on Research Challenges in Information Science (RCIS)",
        year: "2021",
        type: "Conference",
        topic: "Formal Security",
        url: "https://dblp.org/pid/260/5694.html",
        bibtex: `@inproceedings{ali2021rcis,\n  author    = {Aliyu Tanko Ali and Damas P. Gruska},\n  title     = {Formal Modeling of Security Properties in Software and Hardware Systems},\n  booktitle = {RCIS},\n  year      = {2021}\n}`
      }
    ];

    let currentMarkdownText = DEFAULT_CONTENT_MD;
    let activeTabId = 'all';
    let pubYearFilter = 'all';
    let pubTopicFilter = 'all';
    let dblpPublicationsCache = [...CURATED_PUBLICATIONS];

    // Section metadata mapping Markdown `## Headings` to clean tab IDs & icons
    const SECTION_CONFIG = [
      { match: /^about/i, id: 'about', icon: 'fa-user-tie', accent: 'text-[#1E3A8A] dark:text-teal-400' },
      { match: /^research/i, id: 'research', icon: 'fa-microscope', accent: 'text-[#0D9488]' },
      { match: /^project/i, id: 'projects', icon: 'fa-diagram-project', accent: 'text-[#1E3A8A] dark:text-teal-400' },
      { match: /^publication/i, id: 'publications', icon: 'fa-book-open', accent: 'text-[#0D9488]' },
      { match: /^teaching/i, id: 'teaching', icon: 'fa-chalkboard-user', accent: 'text-[#1E3A8A] dark:text-teal-400' },
      { match: /^service/i, id: 'service', icon: 'fa-clipboard-check', accent: 'text-[#0D9488]' },
      { match: /education|cv/i, id: 'cv', icon: 'fa-graduation-cap', accent: 'text-[#1E3A8A] dark:text-teal-400' },
    ];

    function getSectionMeta(headingText, index) {
      for (const cfg of SECTION_CONFIG) {
        if (cfg.match.test(headingText.trim())) return cfg;
      }
      return {
        id: `section-${index}`,
        icon: 'fa-bookmark',
        accent: 'text-[#1E3A8A] dark:text-teal-400'
      };
    }

    // Switch active tab ('all', 'about', 'research', 'projects', 'publications', 'teaching', 'service', 'cv')
    function switchTab(tabId, updateHash = true) {
      activeTabId = tabId;

      // Update active styling on all desktop & mobile tab buttons
      document.querySelectorAll('.nav-tab-btn').forEach(btn => {
        const isTarget = btn.getAttribute('data-tab') === tabId;
        if (isTarget) {
          btn.classList.add('bg-[#0D9488]', 'text-white', 'shadow-xs');
          btn.classList.remove('text-slate-300', 'hover:text-white', 'hover:bg-white/10');
        } else {
          btn.classList.remove('bg-[#0D9488]', 'text-white', 'shadow-xs');
          btn.classList.add('text-slate-300', 'hover:text-white', 'hover:bg-white/10');
        }
      });

      // Show either all sections or only the selected tab section
      document.querySelectorAll('.academic-section-card').forEach(sec => {
        if (tabId === 'all' || sec.id === tabId) {
          sec.classList.remove('hidden');
        } else {
          sec.classList.add('hidden');
        }
      });

      if (updateHash) {
        history.replaceState(null, '', tabId === 'all' ? '#' : `#${tabId}`);
      }
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    // Parse Markdown split by `## Heading` into styled academic tab cards
    function renderMarkdownContent(mdText) {
      const container = document.getElementById('markdown-sections-container');
      const cleanedMd = mdText.replace(/^\s*---\s*$/gm, '');
      const rawSections = cleanedMd.split(/^##\s+/m).filter(s => s.trim().length > 0);

      container.innerHTML = rawSections.map((block, idx) => {
        const newlineIdx = block.indexOf('\n');
        const title = newlineIdx === -1 ? block.trim() : block.slice(0, newlineIdx).trim();
        const bodyMd = newlineIdx === -1 ? '' : block.slice(newlineIdx + 1).trim();
        const meta = getSectionMeta(title, idx);
        const parsedHtml = marked.parse(bodyMd, { breaks: false, gfm: true });
        const isHidden = activeTabId !== 'all' && activeTabId !== meta.id ? 'hidden' : '';

        // Interactive Publications Filter & DBLP Widget inside `## Publications`
        const pubWidget = meta.id === 'publications' ? `
          <div class="mt-5 pt-5 border-t border-slate-100 dark:border-slate-800">
            <div class="flex flex-wrap items-center justify-between gap-3 mb-4">
              <div class="flex flex-wrap items-center gap-2">
                <span class="text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                  Bibliography
                </span>
                <span id="dblp-sync-pill" class="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-teal-50 dark:bg-teal-950/70 text-[#0D9488] dark:text-teal-300 border border-teal-200/60 dark:border-teal-800">
                  <i class="fa-solid fa-rotate fa-spin"></i> Syncing DBLP...
                </span>
              </div>

              <!-- Year & Topic Filters -->
              <div class="flex flex-wrap items-center gap-2 text-xs">
                <select id="pub-topic-select" onchange="setPubTopicFilter(this.value)" aria-label="Filter publications by topic" class="px-2.5 py-1.5 rounded-lg bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 font-medium focus:outline-none focus:ring-2 focus:ring-[#0D9488]">
                  <option value="all">All Topics</option>
                  <option value="Formal Security">Formal Security &amp; Attack Trees</option>
                  <option value="Multi-Agent Systems">Multi-Agent &amp; Cognitive Models</option>
                  <option value="Energy & Mobility">Energy Informatics &amp; V2G</option>
                </select>
                <select id="pub-year-select" onchange="setPubYearFilter(this.value)" aria-label="Filter publications by year" class="px-2.5 py-1.5 rounded-lg bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 font-medium focus:outline-none focus:ring-2 focus:ring-[#0D9488]">
                  <option value="all">All Years</option>
                  <option value="2026">2026</option>
                  <option value="2025">2025</option>
                  <option value="2024">2024</option>
                  <option value="2023">2023</option>
                  <option value="2021">2021</option>
                </select>
              </div>
            </div>
            <div id="dblp-live-list" class="space-y-3"></div>
          </div>
        ` : '';

        return `
          <section id="${meta.id}" class="academic-section-card ${isHidden} scroll-mt-24 bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/90 dark:border-slate-800 shadow-sm p-6 sm:p-8">
            <div class="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-3.5 mb-5">
              <h2 class="text-lg sm:text-xl font-bold text-slate-900 dark:text-white flex items-center gap-2.5">
                <i class="fa-solid ${meta.icon} ${meta.accent}"></i>
                <span>${title}</span>
              </h2>
              ${activeTabId !== 'all' ? `
                <button onclick="switchTab('all')" class="text-xs font-medium text-slate-500 hover:text-[#1E3A8A] dark:text-slate-400 dark:hover:text-teal-400 flex items-center gap-1">
                  <i class="fa-solid fa-layer-group"></i> View All Sections
                </button>
              ` : `
                <button onclick="switchTab('${meta.id}')" class="text-xs font-medium text-slate-400 hover:text-[#1E3A8A] dark:hover:text-teal-400" title="Focus on ${title} tab">
                  Open Tab &rarr;
                </button>
              `}
            </div>
            <div class="md-prose text-slate-700 dark:text-slate-300">
              ${parsedHtml}
            </div>
            ${pubWidget}
          </section>
        `;
      }).join('');

      renderDblpList(dblpPublicationsCache, false);
    }

    // Load external ./content.md when hosted on GitHub Pages; fallback to DEFAULT_CONTENT_MD
    async function loadContentMarkdown() {
      const statusBadge = document.getElementById('md-source-status');
      try {
        const response = await fetch('./content.md', { cache: 'no-store' });
        if (!response.ok) throw new Error('content.md not found externally');
        const text = await response.text();
        if (text && text.trim().length > 20) {
          currentMarkdownText = text;
          statusBadge.textContent = 'Loaded content.md';
        }
      } catch (err) {
        currentMarkdownText = DEFAULT_CONTENT_MD;
        statusBadge.textContent = 'Built-in CV Markdown';
      }
      renderMarkdownContent(currentMarkdownText);
      fetchDblpPublications();
    }

    // Classify publication topic automatically from title/venue keywords
    function classifyTopic(title, venue) {
      const text = `${title} ${venue}`.toLowerCase();
      if (/energy|grid|v2g|vehicle|mobility|renubil|car-sharing|electrification/.test(text)) {
        return 'Energy & Mobility';
      }
      if (/agent|cognitive|passenger|paams|eumas|simulation|abstraction/.test(text)) {
        return 'Multi-Agent Systems';
      }
      return 'Formal Security';
    }

    // =========================================================================
    // LIVE DBLP PUBLICATION FETCHER (pid/260/5694) WITH CURATED FALLBACK
    // =========================================================================
    async function fetchDblpPublications() {
      const apiUrl = 'https://dblp.org/search/publ/api?q=author%3AAliyu_Tanko_Ali%3A&format=json&h=100';

      try {
        const res = await fetch(apiUrl);
        if (!res.ok) throw new Error('DBLP API unavailable');
        const data = await res.json();
        const hits = data?.result?.hits?.hit || [];

        if (hits.length > 0) {
          dblpPublicationsCache = hits.map(h => {
            const info = h.info || {};
            let authorsStr = '';
            if (info.authors && info.authors.author) {
              const arr = Array.isArray(info.authors.author) ? info.authors.author : [info.authors.author];
              authorsStr = arr.map(a => (typeof a === 'string' ? a : a.text)).join(', ');
            }
            const year = String(info.year || '');
            const venue = [info.venue, info.volume ? `Vol. ${info.volume}` : '', info.pages ? `pp. ${info.pages}` : ''].filter(Boolean).join(', ');
            const cleanTitle = (info.title || 'Untitled').replace(/\.$/, '');
            const key = info.key || `ali${year}`;

            return {
              title: cleanTitle,
              authors: authorsStr || 'Aliyu Tanko Ali',
              venue: venue || 'DBLP Indexed Publication',
              year,
              type: info.type || 'Publication',
              topic: classifyTopic(cleanTitle, venue),
              url: info.ee || info.url || 'https://dblp.org/pid/260/5694.html',
              bibtex: `@inproceedings{${key},\n  author    = {${authorsStr}},\n  title     = {${cleanTitle}},\n  booktitle = {${info.venue || ''}},\n  year      = {${year}},\n  url       = {${info.ee || info.url || ''}}\n}`
            };
          }).sort((a, b) => Number(b.year || 0) - Number(a.year || 0));

          renderDblpList(dblpPublicationsCache, true);
          return;
        }
      } catch (err) {
        // Keep curated DBLP fallback list when offline or CORS-restricted
      }
      renderDblpList(dblpPublicationsCache, false);
    }

    function setPubYearFilter(val) {
      pubYearFilter = val;
      renderDblpList(dblpPublicationsCache, null);
    }

    function setPubTopicFilter(val) {
      pubTopicFilter = val;
      renderDblpList(dblpPublicationsCache, null);
    }

    function renderDblpList(items, liveSynced) {
      const pill = document.getElementById('dblp-sync-pill');
      const listEl = document.getElementById('dblp-live-list');
      if (!listEl) return;

      if (pill && liveSynced !== null) {
        pill.innerHTML = liveSynced
          ? `<i class="fa-solid fa-circle-check"></i> ${items.length} Live DBLP Papers`
          : `<i class="fa-solid fa-book"></i> ${items.length} Indexed Papers`;
      }

      const yearSel = document.getElementById('pub-year-select');
      const topicSel = document.getElementById('pub-topic-select');
      if (yearSel) yearSel.value = pubYearFilter;
      if (topicSel) topicSel.value = pubTopicFilter;

      const filtered = items.filter(p => {
        const yearOk = pubYearFilter === 'all' || p.year === pubYearFilter;
        const topicOk = pubTopicFilter === 'all' || p.topic === pubTopicFilter;
        return yearOk && topicOk;
      });

      if (!filtered.length) {
        listEl.innerHTML = `<p class="text-xs text-slate-500 dark:text-slate-400 py-3">No publications match the selected filter. Reset filters to view all works.</p>`;
        return;
      }

      listEl.innerHTML = filtered.map(pub => {
        const originalIdx = items.indexOf(pub);
        return `
          <article class="p-4 rounded-xl bg-slate-50/90 dark:bg-slate-800/40 border border-slate-200/80 dark:border-slate-800 hover:border-[#1E3A8A]/40 dark:hover:border-teal-500/40 transition-colors">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-1.5">
              <div class="flex flex-wrap items-center gap-1.5">
                <span class="px-2 py-0.5 rounded bg-indigo-50 dark:bg-indigo-950/80 text-[#1E3A8A] dark:text-indigo-300 text-[11px] font-semibold">
                  ${pub.year}
                </span>
                <span class="px-2 py-0.5 rounded bg-teal-50 dark:bg-teal-950/70 text-[#0D9488] dark:text-teal-300 text-[11px] font-medium">
                  ${pub.topic}
                </span>
              </div>
              <div class="flex items-center gap-2">
                <a href="${pub.url}" target="_blank" rel="noopener" class="px-2.5 py-1 rounded-md bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:border-[#1E3A8A] text-xs font-medium text-slate-700 dark:text-slate-200 flex items-center gap-1">
                  <i class="fa-solid fa-arrow-up-right-from-square text-[#1E3A8A] dark:text-teal-400"></i> Link / DBLP
                </a>
                <button onclick="openBibtexModal(${originalIdx})" class="px-2.5 py-1 rounded-md bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:border-[#0D9488] text-xs font-medium text-slate-700 dark:text-slate-200 flex items-center gap-1">
                  <i class="fa-solid fa-quote-right text-[#0D9488]"></i> BibTeX
                </button>
              </div>
            </div>
            <h4 class="text-sm sm:text-base font-bold text-slate-900 dark:text-white leading-snug">${pub.title}</h4>
            <p class="text-xs text-slate-600 dark:text-slate-300 mt-1">${pub.authors}</p>
            <p class="text-xs italic text-slate-500 dark:text-slate-400 mt-0.5">${pub.venue}</p>
          </article>
        `;
      }).join('');
    }
      return {
        id: `section-${index}`,
        icon: 'fa-bookmark',
        accent: 'text-[#1E3A8A] dark:text-teal-400'
      };
    }

    // Parse Markdown split by `## Heading` into styled academic cards
    function renderMarkdownContent(mdText) {
      const container = document.getElementById('markdown-sections-container');
      // Remove horizontal rules `---` used between major sections
      const cleanedMd = mdText.replace(/^\s*---\s*$/gm, '');
      const rawSections = cleanedMd.split(/^##\s+/m).filter(s => s.trim().length > 0);

      container.innerHTML = rawSections.map((block, idx) => {
        const newlineIdx = block.indexOf('\n');
        const title = newlineIdx === -1 ? block.trim() : block.slice(0, newlineIdx).trim();
        const bodyMd = newlineIdx === -1 ? '' : block.slice(newlineIdx + 1).trim();
        const meta = getSectionMeta(title, idx);
        const parsedHtml = marked.parse(bodyMd, { breaks: false, gfm: true });

        // Inject live DBLP publications widget inside the Publications section
        const isPubSection = meta.id === 'publications';
        const dblpSlot = isPubSection ? `
          <div class="mt-6 pt-5 border-t border-slate-100 dark:border-slate-800">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-4">
              <div class="flex items-center gap-2">
                <span class="text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                  DBLP Indexed Publications
                </span>
                <span id="dblp-sync-pill" class="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-teal-50 dark:bg-teal-950/70 text-[#0D9488] dark:text-teal-300 border border-teal-200/60 dark:border-teal-800">
                  <i class="fa-solid fa-rotate fa-spin"></i> Syncing DBLP...
                </span>
              </div>
              <a href="https://dblp.org/pid/260/5694.html" target="_blank" rel="noopener" class="text-xs font-semibold text-[#1E3A8A] dark:text-teal-400 hover:underline">
                View full DBLP record &rarr;
              </a>
            </div>
            <div id="dblp-live-list" class="space-y-3"></div>
          </div>
        ` : '';

        return `
          <section id="${meta.id}" class="scroll-mt-24 bg-white dark:bg-slate-900 rounded-2xl border border-slate-200/90 dark:border-slate-800 shadow-sm p-6 sm:p-8">
            <div class="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-3.5 mb-5">
              <h2 class="text-lg sm:text-xl font-bold text-slate-900 dark:text-white flex items-center gap-2.5">
                <i class="fa-solid ${meta.icon} ${meta.accent}"></i>
                <span>${title}</span>
              </h2>
            </div>
            <div class="md-prose text-slate-700 dark:text-slate-300">
              ${parsedHtml}
            </div>
            ${dblpSlot}
          </section>
        `;
      }).join('');

      // Re-render cached DBLP items if already fetched
      if (dblpPublicationsCache.length > 0) {
        renderDblpList(dblpPublicationsCache, true);
      }
    }

    // Load external ./content.md when hosted on GitHub Pages; fallback to DEFAULT_CONTENT_MD
    async function loadContentMarkdown() {
      const statusBadge = document.getElementById('md-source-status');
      try {
        const response = await fetch('./content.md', { cache: 'no-store' });
        if (!response.ok) throw new Error('content.md not found externally');
        const text = await response.text();
        if (text && text.trim().length > 20) {
          currentMarkdownText = text;
          statusBadge.textContent = 'Loaded content.md';
        }
      } catch (err) {
        // Expected when previewing standalone index.html before content.md is uploaded
        currentMarkdownText = DEFAULT_CONTENT_MD;
        statusBadge.textContent = 'Built-in CV Markdown';
      }
      renderMarkdownContent(currentMarkdownText);
      fetchDblpPublications();
    }

    // =========================================================================
    // LIVE DBLP PUBLICATION FETCHER (pid/260/5694)
    // =========================================================================
    async function fetchDblpPublications() {
      const pill = document.getElementById('dblp-sync-pill');
      const apiUrl = 'https://dblp.org/search/publ/api?q=author%3AAliyu_Tanko_Ali%3A&format=json&h=100';

      try {
        const res = await fetch(apiUrl);
        if (!res.ok) throw new Error('DBLP API error');
        const data = await res.json();
        const hits = data?.result?.hits?.hit || [];

        dblpPublicationsCache = hits.map(h => {
          const info = h.info || {};
          let authorsStr = '';
          if (info.authors && info.authors.author) {
            const arr = Array.isArray(info.authors.author) ? info.authors.author : [info.authors.author];
            authorsStr = arr.map(a => (typeof a === 'string' ? a : a.text)).join(', ');
          }
          const year = info.year || '';
          const venue = [info.venue, info.volume ? `Vol. ${info.volume}` : '', info.pages ? `pp. ${info.pages}` : ''].filter(Boolean).join(', ');
          const cleanTitle = (info.title || 'Untitled').replace(/\.$/, '');
          const key = info.key || `ali${year}`;

          return {
            title: cleanTitle,
            authors: authorsStr || 'Aliyu Tanko Ali',
            venue: venue || 'DBLP Indexed Publication',
            year: String(year),
            type: info.type || 'Publication',
            url: info.ee || info.url || 'https://dblp.org/pid/260/5694.html',
            bibtex: `@inproceedings{${key},\n  author    = {${authorsStr}},\n  title     = {${cleanTitle}},\n  booktitle = {${info.venue || ''}},\n  year      = {${year}},\n  url       = {${info.ee || info.url || ''}}\n}`
          };
        }).sort((a, b) => Number(b.year || 0) - Number(a.year || 0));

        renderDblpList(dblpPublicationsCache, true);
      } catch (err) {
        if (pill) {
          pill.innerHTML = `<i class="fa-solid fa-link"></i> Linked to DBLP`;
        }
        const listEl = document.getElementById('dblp-live-list');
        if (listEl) {
          listEl.innerHTML = `
            <div class="p-4 rounded-xl bg-slate-50 dark:bg-slate-800/50 border border-slate-200/80 dark:border-slate-800 text-xs text-slate-600 dark:text-slate-300 flex items-center justify-between gap-3">
              <span>Live DBLP API sync will populate automatically when online, or browse all indexed works directly on DBLP.</span>
              <a href="https://dblp.org/pid/260/5694.html" target="_blank" rel="noopener" class="px-3 py-1.5 rounded-lg bg-[#1E3A8A] text-white font-semibold whitespace-nowrap">Open DBLP</a>
            </div>
          `;
        }
      }
    }

    function renderDblpList(items, synced) {
      const pill = document.getElementById('dblp-sync-pill');
      const listEl = document.getElementById('dblp-live-list');
      if (!listEl) return;

      if (pill && synced) {
        pill.innerHTML = `<i class="fa-solid fa-circle-check"></i> ${items.length} DBLP entries`;
      }

      if (!items.length) {
        listEl.innerHTML = `<p class="text-xs text-slate-500 dark:text-slate-400">No additional DBLP entries returned yet.</p>`;
        return;
      }

      listEl.innerHTML = items.map((pub, idx) => `
        <article class="p-4 rounded-xl bg-slate-50/90 dark:bg-slate-800/40 border border-slate-200/80 dark:border-slate-800 hover:border-[#1E3A8A]/40 dark:hover:border-teal-500/40 transition-colors">
          <div class="flex flex-wrap items-center justify-between gap-2 mb-1">
            <span class="px-2 py-0.5 rounded bg-indigo-50 dark:bg-indigo-950/80 text-[#1E3A8A] dark:text-indigo-300 text-[11px] font-semibold">
              ${pub.type} · ${pub.year}
            </span>
            <div class="flex items-center gap-2">
              <a href="${pub.url}" target="_blank" rel="noopener" class="px-2.5 py-1 rounded-md bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:border-[#1E3A8A] text-xs font-medium text-slate-700 dark:text-slate-200 flex items-center gap-1">
                <i class="fa-solid fa-arrow-up-right-from-square text-[#1E3A8A] dark:text-teal-400"></i> DOI / Link
              </a>
              <button onclick="openBibtexModal(${idx})" class="px-2.5 py-1 rounded-md bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:border-[#0D9488] text-xs font-medium text-slate-700 dark:text-slate-200 flex items-center gap-1">
                <i class="fa-solid fa-quote-right text-[#0D9488]"></i> BibTeX
              </button>
            </div>
          </div>
          <h4 class="text-sm sm:text-base font-bold text-slate-900 dark:text-white leading-snug">${pub.title}</h4>
          <p class="text-xs text-slate-600 dark:text-slate-300 mt-1">${pub.authors}</p>
          <p class="text-xs italic text-slate-500 dark:text-slate-400 mt-0.5">${pub.venue}</p>
        </article>
      `).join('');
    }

    // =========================================================================
    // LIVE MARKDOWN EDITOR DRAWER & DOWNLOADER
    // =========================================================================
    function openMarkdownDrawer() {
      const textarea = document.getElementById('markdown-editor-textarea');
      textarea.value = currentMarkdownText;
      document.getElementById('markdown-drawer').classList.remove('hidden');
    }

    function closeMarkdownDrawer() {
      document.getElementById('markdown-drawer').classList.add('hidden');
    }

    function handleLiveMarkdownInput() {
      const textarea = document.getElementById('markdown-editor-textarea');
      currentMarkdownText = textarea.value;
      renderMarkdownContent(currentMarkdownText);
    }

    function insertMarkdownSnippet(snippet) {
      const textarea = document.getElementById('markdown-editor-textarea');
      const start = textarea.selectionStart;
      const end = textarea.selectionEnd;
      const val = textarea.value;
      textarea.value = val.slice(0, start) + snippet + val.slice(end);
      textarea.selectionStart = textarea.selectionEnd = start + snippet.length;
      textarea.focus();
      handleLiveMarkdownInput();
      showToast('Inserted Markdown snippet!');
    }

    function resetMarkdownToDefault() {
      currentMarkdownText = DEFAULT_CONTENT_MD;
      document.getElementById('markdown-editor-textarea').value = currentMarkdownText;
      renderMarkdownContent(currentMarkdownText);
      showToast('Reset to CV default Markdown.');
    }

    function downloadContentMd() {
      const blob = new Blob([currentMarkdownText], { type: 'text/markdown;charset=utf-8' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'content.md';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
      showToast('Downloaded content.md! Upload it to your GitHub repository.');
    }

    function copyMarkdownToClipboard() {
      copyTextToClipboard(currentMarkdownText, 'Copied content.md to clipboard!');
    }

    // =========================================================================
    // UTILITIES (Photo Preview, BibTeX Modal, Clipboard, Theme, Mobile Menu)
    // =========================================================================
    function previewProfilePhoto(event) {
      const file = event.target.files && event.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = function(e) {
        const img = document.getElementById('profile-photo-img');
        const fallback = document.getElementById('profile-photo-fallback');
        img.src = e.target.result;
        img.style.display = 'block';
        if (fallback) fallback.classList.add('hidden');
        showToast('Portrait preview updated! Save your photo as profile.jpg in GitHub.');
      };
      reader.readAsDataURL(file);
    }

    function openBibtexModal(index) {
      const pub = dblpPublicationsCache[index];
      if (!pub) return;
      document.getElementById('bibtex-content').textContent = pub.bibtex;
      document.getElementById('bibtex-modal').classList.remove('hidden');
    }

    function closeBibtexModal() {
      document.getElementById('bibtex-modal').classList.add('hidden');
    }

    function copyTextToClipboard(text, successMessage) {
      const textarea = document.createElement('textarea');
      textarea.value = text;
      textarea.style.position = 'fixed';
      textarea.style.opacity = '0';
      document.body.appendChild(textarea);
      textarea.select();
      try {
        document.execCommand('copy');
        showToast(successMessage);
      } catch (err) {
        showToast('Unable to copy text.');
      }
      document.body.removeChild(textarea);
    }

    function copyBibtex() {
      copyTextToClipboard(document.getElementById('bibtex-content').textContent, 'BibTeX citation copied!');
    }

    function copyEmail(email) {
      copyTextToClipboard(email, `Copied ${email} to clipboard!`);
    }

    let toastTimeout;
    function showToast(msg) {
      const box = document.getElementById('toast-box');
      document.getElementById('toast-message').textContent = msg;
      box.classList.remove('hidden');
      clearTimeout(toastTimeout);
      toastTimeout = setTimeout(() => box.classList.add('hidden'), 3000);
    }

    const themeToggleBtn = document.getElementById('theme-toggle');
    const themeIcon = document.getElementById('theme-icon');

    function setTheme(isDark) {
      if (isDark) {
        document.documentElement.classList.add('dark');
        themeIcon.classList.replace('fa-moon', 'fa-sun');
        localStorage.setItem('academic-theme', 'dark');
      } else {
        document.documentElement.classList.remove('dark');
        themeIcon.classList.replace('fa-sun', 'fa-moon');
        localStorage.setItem('academic-theme', 'light');
      }
    }

    themeToggleBtn.addEventListener('click', () => {
      setTheme(!document.documentElement.classList.contains('dark'));
    });

    window.addEventListener('hashchange', () => {
      const hashTab = window.location.hash.replace('#', '') || 'all';
      const validTabs = ['all', 'about', 'research', 'projects', 'publications', 'teaching', 'service', 'cv'];
      if (validTabs.includes(hashTab)) switchTab(hashTab, false);
    });

    window.addEventListener('DOMContentLoaded', () => {
      document.getElementById('current-year').textContent = new Date().getFullYear();
      if (localStorage.getItem('academic-theme') === 'dark') setTheme(true);
      const initialHash = window.location.hash.replace('#', '');
      const validTabs = ['all', 'about', 'research', 'projects', 'publications', 'teaching', 'service', 'cv'];
      if (validTabs.includes(initialHash)) activeTabId = initialHash;
      loadContentMarkdown().then(() => switchTab(activeTabId, false));
    });
  </script>
</body>
</html>
