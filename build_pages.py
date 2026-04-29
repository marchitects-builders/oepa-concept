#!/usr/bin/env python3
"""Generate all OEPA multi-page HTML files from shared template."""

import os
from pathlib import Path

OUT_DIR = Path("/home/user/workspace/builds/oepa")

# ---------------- shared partials ----------------

LOGO_SVG = '''<svg class="logo-mark" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
          <circle cx="20" cy="20" r="19" stroke="currentColor" stroke-width="2" fill="none"/>
          <path d="M18 10 L18 30" stroke="currentColor" stroke-width="3.5" stroke-linecap="round"/>
          <path d="M14 14 L18 10" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
          <circle cx="28" cy="14" r="2.5" fill="#0891B2"/>
          <circle cx="30" cy="22" r="2" fill="#E85D4A"/>
          <circle cx="26" cy="28" r="2.5" fill="#D4A843"/>
        </svg>'''

NAV_ITEMS = [
    ("about.html", "About", "about"),
    ("programs.html", "Programs", "programs"),
    ("community.html", "Community", "community"),
    ("get-involved.html", "Get Involved", "get-involved"),
    ("contact.html", "Contact", "contact"),
]


def header(active_key: str) -> str:
    desktop_links = []
    mobile_links = []
    for href, label, key in NAV_ITEMS:
        active_program = (key == "programs" and active_key in {"programs", "earn", "learn", "safe", "mental-health"})
        is_active = key == active_key or active_program
        cls = ' class="is-active"' if is_active else ''
        aria = ' aria-current="page"' if is_active else ''
        desktop_links.append(f'        <a href="./{href}"{cls}{aria}>{label}</a>')
        mobile_cls = ' class="is-active"' if is_active else ''
        mobile_links.append(f'    <a href="./{href}"{mobile_cls} onclick="closeMobileNav()">{label}</a>')

    desktop = "\n".join(desktop_links)
    mobile = "\n".join(mobile_links)

    return f'''  <a href="#main" class="skip-link">Skip to content</a>

  <header class="site-header" role="banner">
    <div class="header-inner">
      <a href="./index.html" class="logo" aria-label="One East Palo Alto home">
        {LOGO_SVG}
        <div class="logo-text">
          One East<br>Palo Alto
        </div>
      </a>

      <nav class="nav-desktop" aria-label="Primary navigation">
{desktop}
      </nav>

      <div class="header-actions">
        <button class="theme-toggle" data-theme-toggle aria-label="Switch to dark mode">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
        </button>
        <a href="./get-involved.html" class="btn btn-primary btn-cta-header">Support OEPA</a>
        <button class="mobile-nav-toggle" aria-label="Open navigation menu" aria-expanded="false" aria-controls="mobile-nav">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
        </button>
      </div>
    </div>
  </header>

  <nav id="mobile-nav" class="mobile-nav" role="navigation" aria-label="Mobile navigation">
    <button class="mobile-nav-close" aria-label="Close navigation menu">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
    </button>
{mobile}
    <a href="./get-involved.html" class="btn btn-primary" onclick="closeMobileNav()" style="margin-top: auto; text-align: center;">Support OEPA</a>
  </nav>
'''


FOOTER = '''  <footer class="site-footer" role="contentinfo">
    <div class="container">
      <div class="footer-top">
        <div class="footer-brand">
          <a href="./index.html" class="logo" aria-label="One East Palo Alto home">
            ''' + LOGO_SVG + '''
            <div class="logo-text">
              One East<br>Palo Alto
            </div>
          </a>
          <p>To serve youth and families, advocate for racial justice and equity, and promote systems change in East Palo Alto, California.</p>
        </div>

        <div class="footer-links">
          <h4>Programs</h4>
          <ul>
            <li><a href="./earn.html">EARN</a></li>
            <li><a href="./learn.html">LEARN</a></li>
            <li><a href="./safe.html">SAFE</a></li>
            <li><a href="./mental-health.html">Mental Health Outreach</a></li>
            <li><a href="./programs.html">All Programs</a></li>
          </ul>
        </div>

        <div class="footer-links">
          <h4>Organization</h4>
          <ul>
            <li><a href="./about.html">About Us</a></li>
            <li><a href="./community.html">Community Voices</a></li>
            <li><a href="./get-involved.html">Get Involved</a></li>
            <li><a href="./contact.html">Contact</a></li>
          </ul>
        </div>
      </div>

      <div class="footer-bottom">
        <div class="footer-legal">
          <p>&copy; 2025 One East Palo Alto. All rights reserved.</p>
          <p>One East Palo Alto is a 501(c)(3) tax exempt nonprofit organization. EIN: 55 0816618. Donations are tax deductible to the extent allowed by law.</p>
          <p>One East Palo Alto does not discriminate on the basis of race, color, national origin, sex, age, disability, or any other protected status in its programs, activities, or employment practices.</p>
          <p>This website is designed to be accessible to people with disabilities in compliance with WCAG 2.1 AA guidelines. If you experience any accessibility barriers, please contact us at <a href="mailto:info@1epa.org">info@1epa.org</a>.</p>
          <p><a href="./contact.html">Privacy Policy</a> &bull; <a href="./contact.html">Terms of Service</a></p>
        </div>
      </div>
    </div>
  </footer>
'''


def page_shell(*, title: str, description: str, active_key: str, body: str, schema_extra: str = "") -> str:
    schema_base = '''  {
    "@context": "https://schema.org",
    "@type": "NGO",
    "name": "One East Palo Alto",
    "alternateName": "OEPA",
    "url": "https://oneepa.org",
    "logo": "https://oneepa.org/assets/logo.svg",
    "description": "To serve youth and families, advocate for racial justice and equity, and promote systems change.",
    "foundingDate": "2000",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "763 Green Street",
      "addressLocality": "East Palo Alto",
      "addressRegion": "CA",
      "postalCode": "94303",
      "addressCountry": "US"
    },
    "telephone": "+1-650-330-7462",
    "email": "info@1epa.org",
    "taxID": "55-0816618",
    "nonprofitStatus": "501c3",
    "areaServed": {
      "@type": "City",
      "name": "East Palo Alto",
      "containedInPlace": {
        "@type": "State",
        "name": "California"
      }
    }
  }'''

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">

  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://oneepa.org">
  <meta property="og:image" content="./assets/hero-community.png">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;500;600;700;800&family=DM+Sans:ital,opsz,wght@0,9..40,300..700;1,9..40,300..700&display=swap" rel="stylesheet">

  <link rel="stylesheet" href="./base.css">
  <link rel="stylesheet" href="./style.css">

  <script type="application/ld+json">
{schema_base}
  </script>
{schema_extra}
</head>
<body>
{header(active_key)}
  <main id="main">
{body}
  </main>

{FOOTER}
  <script src="./site.js"></script>
</body>
</html>
'''


def page_hero(*, eyebrow: str, h1: str, sub: str, tone: str = "", crumbs=None) -> str:
    tone_cls = f" {tone}" if tone else ""
    crumbs = crumbs or []
    crumb_html = ""
    if crumbs:
        items = []
        for i, (href, label) in enumerate(crumbs):
            if href:
                items.append(f'<a href="./{href}">{label}</a>')
            else:
                items.append(f'<span aria-current="page">{label}</span>')
            if i < len(crumbs) - 1:
                items.append('<span aria-hidden="true">/</span>')
        crumb_html = f'        <nav class="breadcrumbs" aria-label="Breadcrumb">{"".join(items)}</nav>\n'

    return f'''    <section class="page-hero{tone_cls}" aria-labelledby="page-heading">
      <div class="page-hero-inner reveal">
{crumb_html}        <span class="page-hero-eyebrow">{eyebrow}</span>
        <h1 id="page-heading">{h1}</h1>
        <p class="page-hero-sub">{sub}</p>
      </div>
    </section>
'''


# ---------------- page bodies ----------------

def index_body() -> str:
    return '''
    <section class="hero" aria-labelledby="hero-heading">
      <div class="hero-bg">
        <img src="./assets/hero-community.png" alt="Community members gathered together in an outdoor meeting in East Palo Alto" width="1920" height="1080" loading="eager">
        <div class="hero-overlay"></div>
      </div>
      <div class="hero-content">
        <div class="hero-badge">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
          25 Years of Community Leadership
        </div>
        <h1 id="hero-heading">Building Power in East Palo Alto</h1>
        <p class="hero-sub">Developing resident leaders, brokering resources, and advocating for the social, educational, and economic wellbeing of our community since 2000.</p>
        <div class="hero-ctas">
          <a href="./get-involved.html" class="btn btn-primary">Get Involved</a>
          <a href="./programs.html" class="btn btn-outline">Our Programs</a>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="programs-heading">
      <div class="container">
        <div class="reveal">
          <span class="section-label">What We Do</span>
          <h2 id="programs-heading" class="section-title">Programs That Build Power</h2>
          <p class="section-desc">Our programs address the root causes of inequity by centering community voice, building capacity, and creating pathways to opportunity.</p>
        </div>

        <div class="programs-grid reveal-children">

          <a href="./earn.html" class="program-card-link">
          <div class="program-card">
            <div class="program-icon">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
            </div>
            <h3>EARN</h3>
            <p class="program-name">Economic Advancement and Workforce Development</p>
            <p>Providing employment pathways, job skills training, and economic opportunities for East Palo Alto residents through community partnerships and our Sponsored Employment Program.</p>
            <span class="program-tag">Workforce Development</span>
            <span class="program-cta">Learn more <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></span>
          </div>
          </a>

          <a href="./learn.html" class="program-card-link">
          <div class="program-card">
            <div class="program-icon">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>
            </div>
            <h3>LEARN</h3>
            <p class="program-name">Educational Support and Enrichment</p>
            <p>Equipping youth and families with educational resources, mentoring, and enrichment programs that close achievement gaps and build academic confidence.</p>
            <span class="program-tag">Education</span>
            <span class="program-cta">Learn more <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></span>
          </div>
          </a>

          <a href="./safe.html" class="program-card-link">
          <div class="program-card">
            <div class="program-icon">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
            </div>
            <h3>SAFE</h3>
            <p class="program-name">Community Safety and Youth Violence Prevention</p>
            <p>Reducing violence and building safety through youth intervention, community mentoring, and the East Palo Alto Crime Reduction Task Force partnership.</p>
            <span class="program-tag">Community Safety</span>
            <span class="program-cta">Learn more <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></span>
          </div>
          </a>

          <a href="./mental-health.html" class="program-card-link">
          <div class="program-card">
            <div class="program-icon">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>
            </div>
            <h3>Mental Health Outreach</h3>
            <p class="program-name">EPA Partnership for Mental Health Outreach</p>
            <p>A collaborative initiative with El Concilio, Free At Last, and Pacific Tonga providing culturally responsive mental health services to our diverse community.</p>
            <span class="program-tag">Mental Health</span>
            <span class="program-cta">Learn more <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></span>
          </div>
          </a>

        </div>

        <div style="margin-top: var(--space-10); text-align: center;" class="reveal">
          <a href="./programs.html" class="btn btn-outline">View All Programs</a>
        </div>
      </div>
    </section>

    <section class="section section-dark" aria-labelledby="impact-heading">
      <div class="container">
        <div class="reveal" style="text-align: center;">
          <span class="section-label">Our Impact</span>
          <h2 id="impact-heading" class="section-title" style="color: #fff;">A Quarter Century of Community Leadership</h2>
          <p class="section-desc" style="margin-inline: auto;">Since 2000, One East Palo Alto has been at the heart of grassroots organizing, building resident power and transforming our neighborhood from the inside out.</p>
        </div>
        <div class="impact-stats reveal-children">
          <div class="stat">
            <div class="stat-number" data-count="25">0</div>
            <div class="stat-label">Years Serving East Palo Alto</div>
            <div class="stat-divider"></div>
          </div>
          <div class="stat">
            <div class="stat-number" data-count="1054" data-suffix="+">0</div>
            <div class="stat-label">Youth and Young Adults Served Through SEP</div>
            <div class="stat-divider"></div>
          </div>
          <div class="stat">
            <div class="stat-number" data-count="30" data-suffix="+">0</div>
            <div class="stat-label">Community and Agency Partners</div>
            <div class="stat-divider"></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="about-teaser-heading">
      <div class="container">
        <div class="two-col">
          <div class="col-image reveal">
            <img src="./assets/about-hands.png" alt="Community members joining hands together in unity" width="800" height="600" loading="lazy" decoding="async">
          </div>
          <div class="reveal">
            <span class="section-label">About OEPA</span>
            <h2 id="about-teaser-heading" class="section-title">By the Community, For the Community</h2>
            <p class="section-desc" style="margin-bottom: var(--space-6);">One East Palo Alto was founded in 2000 with a clear vision: the people who live in a community are best positioned to lead its transformation. We do not do charity. We build power.</p>
            <a href="./about.html" class="btn btn-outline">Read Our Story</a>
          </div>
        </div>
      </div>
    </section>

    <section class="cta-section" aria-labelledby="cta-heading">
      <div class="container">
        <div class="reveal">
          <h2 id="cta-heading" class="section-title">Join the Movement</h2>
          <p class="section-desc">Every act of solidarity strengthens our community. There are many ways to be part of the change.</p>
        </div>

        <div class="cta-cards reveal-children">
          <div class="cta-card">
            <div class="cta-card-icon">
              <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
            </div>
            <h3>Volunteer</h3>
            <p>Become a community mentor, join a task force, or support our programs with your time and skills.</p>
          </div>

          <div class="cta-card">
            <div class="cta-card-icon">
              <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>
            </div>
            <h3>Donate</h3>
            <p>Your contribution directly funds youth employment, education, safety programs, and mental health outreach.</p>
          </div>

          <div class="cta-card">
            <div class="cta-card-icon">
              <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
            </div>
            <h3>Attend Events</h3>
            <p>Come to community gatherings, town halls, and celebrations. Your presence builds power.</p>
          </div>
        </div>

        <div style="margin-top: var(--space-10); text-align: center;" class="reveal">
          <a href="./get-involved.html" class="btn" style="background: #fff; color: var(--color-primary); font-weight: 700;">
            Explore Ways to Help
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>
          </a>
        </div>
      </div>
    </section>

    <section class="section" style="background: var(--color-surface-2);" aria-labelledby="contact-teaser-heading">
      <div class="container" style="text-align: center;">
        <div class="reveal">
          <span class="section-label">Contact</span>
          <h2 id="contact-teaser-heading" class="section-title">We Are Here for Our Community</h2>
          <p class="section-desc" style="margin-inline: auto; margin-bottom: var(--space-6);">Stop by our offices at 763 Green Street, give us a call at (650) 330 7462, or send a message anytime.</p>
          <a href="./contact.html" class="btn btn-primary">Get In Touch</a>
        </div>
      </div>
    </section>
'''


def about_body() -> str:
    hero = page_hero(
        eyebrow="About OEPA",
        h1="Community Self Determination",
        sub="Twenty five years of resident leadership, grassroots organizing, and a refusal to settle for charity when our community deserves power.",
        crumbs=[("index.html", "Home"), ("", "About")]
    )
    return hero + '''
    <section class="section">
      <div class="container">
        <div class="two-col">
          <div class="col-image reveal">
            <img src="./assets/about-hands.png" alt="Community members joining hands together in unity" width="800" height="600" loading="lazy" decoding="async">
          </div>
          <div class="reveal">
            <span class="section-label">Our Story</span>
            <h2 class="section-title">By the Community, For the Community</h2>
            <div class="prose">
              <p>One East Palo Alto was founded in 2000 with a clear vision: the people who live in a community are best positioned to lead its transformation. We do not do charity. We build <strong>power</strong>.</p>
              <p>For a quarter century we have walked alongside neighbors, organized residents, and pressed institutions to deliver on the promises owed to our community. Our work is rooted in the belief that East Palo Alto is rich in talent, knowledge, and care, and that real change happens when those closest to the issues lead the response.</p>
              <p>As conveners of the East Palo Alto Crime Reduction Task Force and leaders in community organizing, we center the voices of those most impacted by systemic inequity to drive real, lasting change.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section" style="background: var(--color-surface-2);">
      <div class="container">
        <div class="feature-grid cols-3 reveal-children">
          <div class="feature">
            <div class="feature-icon">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>
            </div>
            <h3>Mission</h3>
            <p>To serve youth and families, advocate for racial justice and equity, and promote systems change in East Palo Alto.</p>
          </div>
          <div class="feature tone-secondary">
            <div class="feature-icon">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3 7 10 7 10 7 10 7"/><circle cx="12" cy="12" r="3"/></svg>
            </div>
            <h3>Vision</h3>
            <p>An East Palo Alto where every resident has the power, resources, and voice to shape a thriving, equitable community.</p>
          </div>
          <div class="feature tone-accent">
            <div class="feature-icon">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15 9 22 9 17 14 19 22 12 18 5 22 7 14 2 9 9 9 12 2"/></svg>
            </div>
            <h3>Approach</h3>
            <p>We develop resident leaders, broker resources, build organizational capacity, and advocate for systemic change.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="reveal">
          <span class="section-label">What Guides Us</span>
          <h2 class="section-title">Our Values</h2>
          <p class="section-desc">Five commitments that anchor every program, partnership, and decision we make.</p>
        </div>
        <div class="feature-grid cols-3 reveal-children">
          <div class="feature">
            <div class="feature-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg></div>
            <h3>Racial Justice</h3>
            <p>We confront systemic racism and work to dismantle the structures that produce inequity in our community.</p>
          </div>
          <div class="feature tone-secondary">
            <div class="feature-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg></div>
            <h3>Resident Leadership</h3>
            <p>The people most affected by an issue must lead the response. We invest in training and supporting resident leaders.</p>
          </div>
          <div class="feature tone-accent">
            <div class="feature-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg></div>
            <h3>Equity</h3>
            <p>Equal opportunity is not enough. Equity means redistributing resources and power to those who have been denied both.</p>
          </div>
          <div class="feature tone-violet">
            <div class="feature-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg></div>
            <h3>Systems Change</h3>
            <p>Lasting change requires shifting institutions, policies, and practices, not just providing services.</p>
          </div>
          <div class="feature">
            <div class="feature-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg></div>
            <h3>Youth Empowerment</h3>
            <p>Young people are not the future. They are the present, and their leadership shapes our work today.</p>
          </div>
          <div class="feature tone-secondary">
            <div class="feature-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg></div>
            <h3>Cultural Responsiveness</h3>
            <p>Our work meets people where they are, in their language, with respect for their experiences and traditions.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section" style="background: var(--color-surface-2);">
      <div class="container">
        <div class="reveal">
          <span class="section-label">Leadership</span>
          <h2 class="section-title">The People Behind the Work</h2>
          <p class="section-desc">A team of community leaders, organizers, and advocates rooted in East Palo Alto.</p>
        </div>
        <div class="team-grid reveal-children">
          <div class="team-card">
            <div class="team-avatar">VM</div>
            <div class="team-name">Violet Mitchell</div>
            <div class="team-role">Executive Director</div>
          </div>
          <div class="team-card">
            <div class="team-avatar">JR</div>
            <div class="team-name">Jorge Ramirez</div>
            <div class="team-role">Director of Programs</div>
          </div>
          <div class="team-card">
            <div class="team-avatar">AT</div>
            <div class="team-name">Aisha Thompson</div>
            <div class="team-role">Community Engagement Lead</div>
          </div>
          <div class="team-card">
            <div class="team-avatar">DK</div>
            <div class="team-name">David Kahale</div>
            <div class="team-role">Operations Director</div>
          </div>
        </div>
        <p style="margin-top: var(--space-8); font-size: var(--text-sm); color: var(--color-text-muted); text-align: center;">Full board of directors and staff bios available upon request. <a href="./contact.html">Contact us</a> to learn more.</p>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="cta-band reveal">
          <div>
            <h3>Ready to support our work?</h3>
            <p>Whether you live in East Palo Alto or care about the future of our community, there is a place for you here.</p>
          </div>
          <div class="cta-band-actions">
            <a href="./get-involved.html" class="btn btn-primary">Get Involved</a>
            <a href="./programs.html" class="btn btn-outline">See Our Programs</a>
          </div>
        </div>
      </div>
    </section>
'''


def programs_body() -> str:
    hero = page_hero(
        eyebrow="What We Do",
        h1="Programs That Build Power",
        sub="Four interconnected program areas that address the root causes of inequity by centering community voice, building capacity, and creating real pathways to opportunity.",
        crumbs=[("index.html", "Home"), ("", "Programs")]
    )
    return hero + '''
    <section class="section">
      <div class="container">
        <div class="programs-grid reveal-children">

          <a href="./earn.html" class="program-card-link">
          <div class="program-card">
            <div class="program-icon">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
            </div>
            <h3>EARN</h3>
            <p class="program-name">Economic Advancement and Workforce Development</p>
            <p>Providing employment pathways, job skills training, and economic opportunities for East Palo Alto residents through community partnerships and our Sponsored Employment Program. Over 1,054 youth and young adults have built careers through SEP.</p>
            <span class="program-tag">Workforce Development</span>
            <span class="program-cta">Explore EARN <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></span>
          </div>
          </a>

          <a href="./learn.html" class="program-card-link">
          <div class="program-card">
            <div class="program-icon">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>
            </div>
            <h3>LEARN</h3>
            <p class="program-name">Educational Support and Enrichment</p>
            <p>Equipping youth and families with educational resources, mentoring, and enrichment programs that close achievement gaps and build academic confidence. From early childhood through college persistence, we walk with families every step.</p>
            <span class="program-tag">Education</span>
            <span class="program-cta">Explore LEARN <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></span>
          </div>
          </a>

          <a href="./safe.html" class="program-card-link">
          <div class="program-card">
            <div class="program-icon">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
            </div>
            <h3>SAFE</h3>
            <p class="program-name">Community Safety and Youth Violence Prevention</p>
            <p>Reducing violence and building safety through youth intervention, community mentoring, and the East Palo Alto Crime Reduction Task Force partnership. Real public safety is built by and with the community, not imposed upon it.</p>
            <span class="program-tag">Community Safety</span>
            <span class="program-cta">Explore SAFE <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></span>
          </div>
          </a>

          <a href="./mental-health.html" class="program-card-link">
          <div class="program-card">
            <div class="program-icon">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>
            </div>
            <h3>Mental Health Outreach</h3>
            <p class="program-name">EPA Partnership for Mental Health Outreach</p>
            <p>A collaborative initiative with El Concilio, Free At Last, and Pacific Tonga providing culturally responsive mental health services to our diverse community. Care that meets people in their language, traditions, and lived experience.</p>
            <span class="program-tag">Mental Health</span>
            <span class="program-cta">Explore EPAPMHO <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></span>
          </div>
          </a>

        </div>
      </div>
    </section>

    <section class="section section-dark" aria-labelledby="impact-heading">
      <div class="container">
        <div class="reveal" style="text-align: center;">
          <span class="section-label">Outcomes</span>
          <h2 id="impact-heading" class="section-title" style="color: #fff;">Programs Backed by Decades of Practice</h2>
          <p class="section-desc" style="margin-inline: auto;">Numbers tell only part of the story. Behind every figure are families, youth, and neighbors whose lives we have walked alongside.</p>
        </div>
        <div class="impact-stats reveal-children">
          <div class="stat">
            <div class="stat-number" data-count="25">0</div>
            <div class="stat-label">Years Serving East Palo Alto</div>
            <div class="stat-divider"></div>
          </div>
          <div class="stat">
            <div class="stat-number" data-count="1054" data-suffix="+">0</div>
            <div class="stat-label">Youth and Young Adults Served Through SEP</div>
            <div class="stat-divider"></div>
          </div>
          <div class="stat">
            <div class="stat-number" data-count="30" data-suffix="+">0</div>
            <div class="stat-label">Community and Agency Partners</div>
            <div class="stat-divider"></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="cta-band reveal">
          <div>
            <h3>Want to bring a program to your school, agency, or block?</h3>
            <p>Our team partners with schools, faith groups, agencies, and resident associations to deliver programming that fits the community.</p>
          </div>
          <div class="cta-band-actions">
            <a href="./contact.html" class="btn btn-primary">Talk With Us</a>
            <a href="./get-involved.html" class="btn btn-outline">Get Involved</a>
          </div>
        </div>
      </div>
    </section>
'''


# ---------- program detail pages ----------

def program_detail(*, key, tone, eyebrow, h1, sub, intro, what_we_do_items, who_for, partners=None, faqs=None, related=None):
    parts = []
    parts.append(page_hero(
        eyebrow=eyebrow, h1=h1, sub=sub, tone=f"tone-{tone}",
        crumbs=[("index.html", "Home"), ("programs.html", "Programs"), ("", h1)]
    ))

    # Intro + key features
    feat_items = []
    feat_tones = ["", "tone-secondary", "tone-accent", "tone-violet"]
    for i, (title, body, icon) in enumerate(what_we_do_items):
        t = feat_tones[i % 4]
        feat_items.append(f'''          <div class="feature {t}">
            <div class="feature-icon">{icon}</div>
            <h3>{title}</h3>
            <p>{body}</p>
          </div>''')
    feat_html = "\n".join(feat_items)

    parts.append(f'''
    <section class="section">
      <div class="container">
        <div class="reveal">
          <span class="section-label">Overview</span>
          <h2 class="section-title">What This Program Does</h2>
          <div class="prose">
{intro}
          </div>
        </div>

        <div class="feature-grid reveal-children" style="margin-top: var(--space-12);">
{feat_html}
        </div>
      </div>
    </section>

    <section class="section" style="background: var(--color-surface-2);">
      <div class="container">
        <div class="two-col">
          <div class="reveal">
            <span class="section-label">Who It Is For</span>
            <h2 class="section-title">Who We Serve</h2>
            <div class="prose">
{who_for}
            </div>
          </div>
          <div class="col-image reveal">
            <img src="./assets/about-hands.png" alt="Community members supporting one another" width="800" height="600" loading="lazy" decoding="async">
          </div>
        </div>
      </div>
    </section>
''')

    if partners:
        partner_html = "\n".join(f'          <div class="feature"><h3>{p[0]}</h3><p>{p[1]}</p></div>' for p in partners)
        parts.append(f'''
    <section class="section">
      <div class="container">
        <div class="reveal">
          <span class="section-label">Collaboration</span>
          <h2 class="section-title">Our Partners</h2>
          <p class="section-desc">We do this work alongside trusted community organizations and public agencies.</p>
        </div>
        <div class="feature-grid cols-3 reveal-children">
{partner_html}
        </div>
      </div>
    </section>
''')

    if faqs:
        faq_html = "\n".join(f'''          <details class="faq-item">
            <summary>{q}</summary>
            <div class="faq-answer">{a}</div>
          </details>''' for q, a in faqs)
        parts.append(f'''
    <section class="section" style="background: var(--color-surface-2);">
      <div class="container">
        <div class="reveal">
          <span class="section-label">Common Questions</span>
          <h2 class="section-title">Frequently Asked</h2>
        </div>
        <div class="faq-list reveal">
{faq_html}
        </div>
      </div>
    </section>
''')

    if related:
        rel_html = "\n".join(f'''          <a href="./{href}" class="teaser">
            <h3>{title}</h3>
            <p>{desc}</p>
            <span class="teaser-link">Learn more <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></span>
          </a>''' for href, title, desc in related)
        parts.append(f'''
    <section class="section">
      <div class="container">
        <div class="reveal">
          <span class="section-label">Explore More</span>
          <h2 class="section-title">Related Programs</h2>
        </div>
        <div class="teaser-grid reveal-children">
{rel_html}
        </div>
      </div>
    </section>
''')

    parts.append('''
    <section class="cta-section">
      <div class="container" style="text-align: center;">
        <div class="reveal">
          <h2 class="section-title">Get Involved</h2>
          <p class="section-desc" style="margin-inline: auto;">Volunteer, donate, refer a young person, or partner with us. Every contribution builds power.</p>
          <div style="margin-top: var(--space-8); display: flex; gap: var(--space-3); justify-content: center; flex-wrap: wrap;">
            <a href="./get-involved.html" class="btn" style="background: #fff; color: var(--color-primary); font-weight: 700;">Support This Program</a>
            <a href="./contact.html" class="btn btn-outline" style="border-color: rgba(255,255,255,0.4); color: #fff;">Contact Us</a>
          </div>
        </div>
      </div>
    </section>
''')
    return "\n".join(parts)


def earn_body():
    return program_detail(
        key="earn", tone="earn",
        eyebrow="EARN Program",
        h1="Economic Advancement and Workforce Development",
        sub="Pathways to good jobs, real skills, and economic mobility for East Palo Alto residents, anchored by our Sponsored Employment Program.",
        intro='''              <p>EARN is OEPA\'s response to the persistent gap between the wealth surrounding East Palo Alto and the opportunities available to our residents. We connect youth and adults to paid work, skills training, and career pathways that lead to stable, dignified employment.</p>
              <p>Our flagship initiative, the <strong>Sponsored Employment Program</strong> (SEP), has placed more than 1,054 youth and young adults into paid summer and year round positions across local employers, public agencies, and community organizations. SEP is more than a job placement service. It is a launchpad for first careers, professional networks, and economic identity.</p>''',
        what_we_do_items=[
            ("Sponsored Employment Program",
             "Paid placements for youth ages 14 to 24, with employer matching, mentorship, and wraparound support.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 7h-3V5a2 2 0 0 0-2-2H9a2 2 0 0 0-2 2v2H4a1 1 0 0 0-1 1v11a1 1 0 0 0 1 1h16a1 1 0 0 0 1-1V8a1 1 0 0 0-1-1z"/></svg>'),
            ("Job Readiness Training",
             "Resume building, interview practice, workplace communication, and financial literacy workshops.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>'),
            ("Career Coaching",
             "One on one coaching with adults navigating career changes, certifications, and advancement opportunities.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="7" r="4"/><path d="M5.5 21a6.5 6.5 0 0 1 13 0"/></svg>'),
            ("Employer Partnerships",
             "Building durable relationships with local businesses, tech companies, and public agencies to open hiring pipelines.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 11H4a2 2 0 0 0-2 2v8h20v-8a2 2 0 0 0-2-2h-5"/><path d="M12 15v6"/></svg>'),
        ],
        who_for='''              <ul>
                <li><strong>Youth ages 14 to 24</strong> seeking first jobs, summer work, and career exploration</li>
                <li><strong>Adults reentering the workforce</strong> after caregiving, incarceration, or unemployment</li>
                <li><strong>Workers seeking advancement</strong> through certifications, language upgrades, and coaching</li>
                <li><strong>Employers</strong> who want to invest in local hiring and equitable pipelines</li>
              </ul>
              <p>Eligibility for SEP centers East Palo Alto residents and surrounding mid Peninsula communities. We welcome inquiries from anyone interested in our broader workforce services.</p>''',
        partners=[
            ("Local Employers", "Restaurants, retailers, professional offices, and small businesses across the Peninsula."),
            ("Public Agencies", "City of East Palo Alto, San Mateo County, and regional public sector partners."),
            ("Tech Sector Partners", "Companies that have committed to local hiring and apprenticeship pipelines."),
        ],
        faqs=[
            ("Who is eligible for the Sponsored Employment Program?",
             "SEP serves youth ages 14 to 24 who live in East Palo Alto and the surrounding mid Peninsula. Priority is given to first time job seekers and youth referred through schools and community partners."),
            ("Are SEP placements paid?",
             "Yes. All SEP placements are paid at or above the local living wage standard. OEPA partners with employers to subsidize wages so that more young people can access quality first jobs."),
            ("How can my business partner with EARN?",
             "We welcome employer partners who want to host SEP placements, offer apprenticeships, or commit to local hiring practices. Reach out through our contact page to start a conversation."),
        ],
        related=[
            ("learn.html", "LEARN", "Educational support that complements workforce readiness from early childhood through college."),
            ("safe.html", "SAFE", "Community safety initiatives that create the conditions for young people to thrive at work and in school."),
        ],
    )


def learn_body():
    return program_detail(
        key="learn", tone="learn",
        eyebrow="LEARN Program",
        h1="Educational Support and Enrichment",
        sub="Walking with families through every stage of education, from early childhood through college persistence and beyond.",
        intro='''              <p>LEARN exists because the educational outcomes of East Palo Alto students should never be predicted by zip code. We invest in students, parents, and educators with a mix of direct programming, advocacy, and partnership with schools.</p>
              <p>Our work spans early childhood enrichment, after school tutoring, college and career advising, and parent leadership development. We believe families are the first and most important teachers, and our work meets parents as partners, not problems to be solved.</p>''',
        what_we_do_items=[
            ("After School Enrichment",
             "Homework help, literacy circles, and creative learning labs hosted in trusted community spaces.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>'),
            ("College and Career Advising",
             "Application support, scholarship navigation, and persistence coaching for first generation college students.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>'),
            ("Parent Leadership",
             "Workshops, advocacy training, and peer networks that equip parents to engage schools as informed partners.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/></svg>'),
            ("Early Childhood Enrichment",
             "Family literacy, kindergarten readiness, and developmental support for our youngest learners and their caregivers.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M8 14s1.5 2 4 2 4-2 4-2"/><line x1="9" y1="9" x2="9.01" y2="9"/><line x1="15" y1="9" x2="15.01" y2="9"/></svg>'),
        ],
        who_for='''              <ul>
                <li><strong>K through 12 students</strong> in East Palo Alto schools</li>
                <li><strong>First generation college students</strong> and their families</li>
                <li><strong>Parents and caregivers</strong> seeking advocacy training and peer support</li>
                <li><strong>Early childhood families</strong> with children ages 0 to 5</li>
              </ul>
              <p>Programs are offered in English and Spanish, with translation support available for additional languages including Tongan and Samoan.</p>''',
        partners=[
            ("Ravenswood City School District", "Site based programming, family engagement, and aligned outcomes work."),
            ("Sequoia Union High School District", "College advising, persistence coaching, and counselor partnerships."),
            ("Stanford and Local Universities", "Tutoring corps, mentorship pipelines, and scholarship support."),
        ],
        faqs=[
            ("Are LEARN programs free?",
             "Yes. All LEARN programming is offered at no cost to East Palo Alto families. We are funded by foundations, individual donors, and public partners."),
            ("In what languages are services offered?",
             "Programs are routinely offered in English and Spanish. We provide translation and interpretation in Tongan, Samoan, and other community languages on request."),
            ("How do I enroll my child?",
             "Reach out through our contact page or visit our Green Street office. Our team will help match your family with the right programs based on age, school, and goals."),
        ],
        related=[
            ("earn.html", "EARN", "Career pathways and paid work for youth, often a natural next step after LEARN programming."),
            ("mental-health.html", "Mental Health Outreach", "Whole family wellness support that complements educational work."),
        ],
    )


def safe_body():
    return program_detail(
        key="safe", tone="safe",
        eyebrow="SAFE Program",
        h1="Community Safety and Youth Violence Prevention",
        sub="Real public safety is built by and with the community, not imposed upon it. SAFE invests in the people, relationships, and conditions that prevent violence before it begins.",
        intro='''              <p>SAFE is rooted in a simple belief: communities know how to keep themselves safe when given the resources and respect to do so. We coordinate the East Palo Alto Crime Reduction Task Force, run violence intervention and youth diversion programs, and advocate for public safety strategies that center healing rather than punishment.</p>
              <p>Our work pairs trusted community mentors with young people at the highest risk of involvement in or harm from violence. We meet families in moments of crisis with case management, conflict resolution, and long term support.</p>''',
        what_we_do_items=[
            ("EPA Crime Reduction Task Force",
             "Convening city, county, school, faith, and resident leaders to coordinate prevention strategies that work.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>'),
            ("Youth Violence Intervention",
             "Credible messengers and community mentors providing direct support to youth most impacted by violence.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>'),
            ("Conflict Resolution and Mediation",
             "On the ground response, peace circles, and family mediation to interrupt cycles of harm.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M8 12h8"/></svg>'),
            ("Reentry and Diversion Support",
             "Coaching, case management, and connection to jobs, housing, and care for residents returning home.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12h18"/><polyline points="11 5 18 12 11 19"/></svg>'),
        ],
        who_for='''              <ul>
                <li><strong>Youth ages 12 to 24</strong> at elevated risk of violence involvement or harm</li>
                <li><strong>Families</strong> navigating loss, conflict, or system involvement</li>
                <li><strong>Residents returning home</strong> from incarceration</li>
                <li><strong>Community partners</strong> in safety, faith, education, and public agencies</li>
              </ul>
              <p>SAFE programming is voluntary, confidential, and rooted in trusted relationships. Anyone in East Palo Alto can self refer or be referred by a community member, school, or agency.</p>''',
        partners=[
            ("City of East Palo Alto", "Joint planning, public safety coordination, and shared accountability."),
            ("San Mateo County Health and Probation", "Care coordination and reentry navigation."),
            ("Faith and Community Leaders", "Trusted messengers and conveners who anchor the Task Force."),
        ],
        faqs=[
            ("How is SAFE different from policing?",
             "SAFE is community led prevention and intervention. We do not perform law enforcement functions. Our team works upstream of harm, building relationships, mediating conflict, and connecting people to opportunity and care."),
            ("Is SAFE programming confidential?",
             "Yes. Participation is voluntary and confidential within the limits required by law. We protect the trust of the youth and families we walk alongside."),
            ("How can I refer someone to SAFE?",
             "Anyone can reach out through our contact page or by calling our office. We will respond quickly and respectfully."),
        ],
        related=[
            ("mental-health.html", "Mental Health Outreach", "Trauma informed care that often pairs with violence intervention work."),
            ("earn.html", "EARN", "Economic opportunity is one of the strongest drivers of long term safety."),
        ],
    )


def mental_health_body():
    return program_detail(
        key="mental-health", tone="mh",
        eyebrow="EPAPMHO",
        h1="EPA Partnership for Mental Health Outreach",
        sub="A collaborative initiative providing culturally responsive mental health services in our community languages and traditions, alongside El Concilio, Free At Last, and Pacific Tonga.",
        intro='''              <p>The East Palo Alto Partnership for Mental Health Outreach (EPAPMHO) was built on a clear truth: mental health care must meet people where they are, in their language, and within the cultural fabric of their lives. Anything less leaves families behind.</p>
              <p>OEPA convenes EPAPMHO alongside three trusted community partners. Together we offer outreach, education, light touch counseling, peer support, and warm handoffs to clinical care for community members who would not otherwise be reached.</p>''',
        what_we_do_items=[
            ("Community Outreach",
             "Trusted outreach workers connect with residents at schools, churches, community events, and door to door.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>'),
            ("Wellness Education",
             "Workshops on stress, grief, parenting, substance use, and healing rooted in cultural knowledge.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>'),
            ("Peer Support Circles",
             "Facilitated peer groups in Spanish, Tongan, Samoan, and English where neighbors hold space for one another.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="9" cy="7" r="4"/><path d="M3 21v-2a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v2"/><circle cx="17" cy="7" r="4"/></svg>'),
            ("Warm Handoffs to Care",
             "Direct, supported connections to clinical providers, with follow through to ensure people are not lost in referrals.",
             '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>'),
        ],
        who_for='''              <ul>
                <li><strong>Spanish speaking</strong> residents and families</li>
                <li><strong>Pacific Islander</strong> community members, especially Tongan and Samoan families</li>
                <li><strong>Black and African American</strong> residents seeking culturally rooted care</li>
                <li><strong>Anyone</strong> in East Palo Alto navigating stress, loss, or mental health challenges</li>
              </ul>
              <p>Services are free, confidential, and offered in multiple community languages. No insurance, documentation, or referral is required.</p>''',
        partners=[
            ("El Concilio", "Latino community partner providing bilingual outreach, education, and support services."),
            ("Free At Last", "Long standing recovery and wellness partner serving Black and African American residents."),
            ("Pacific Tonga", "Pacific Islander community partner anchoring outreach for Tongan and Samoan families."),
        ],
        faqs=[
            ("Is EPAPMHO clinical therapy?",
             "EPAPMHO provides outreach, education, peer support, and warm handoffs. We are not a clinical therapy provider, but we connect people to trusted clinical partners and walk with them through the referral."),
            ("Are services free?",
             "Yes. All EPAPMHO services are free and do not require insurance, documentation, or formal intake."),
            ("In what languages are services offered?",
             "Spanish, Tongan, Samoan, and English are routinely supported. We work to accommodate other languages as needed."),
        ],
        related=[
            ("safe.html", "SAFE", "Community safety and violence intervention often intersects with mental health support."),
            ("learn.html", "LEARN", "Family wellness is the foundation for educational success."),
        ],
    )


def community_body():
    hero = page_hero(
        eyebrow="Community Voices",
        h1="Stories From Our Neighbors",
        sub="The real measure of our work is in the lives of the people we walk alongside. These are some of their stories.",
        crumbs=[("index.html", "Home"), ("", "Community")]
    )
    return hero + '''
    <section class="section">
      <div class="container">
        <div class="testimonials-grid reveal-children">
          <div class="testimonial-card">
            <span class="testimonial-quote" aria-hidden="true">&ldquo;</span>
            <blockquote>OEPA gave me my first real job through the Sponsored Employment Program. That summer changed everything for me. I learned skills, found a mentor, and saw a future I did not think was possible.</blockquote>
            <div class="testimonial-author">
              <div class="testimonial-avatar">M</div>
              <div>
                <div class="testimonial-name">Marcus T.</div>
                <div class="testimonial-role">SEP Graduate, Class of 2019</div>
              </div>
            </div>
          </div>

          <div class="testimonial-card">
            <span class="testimonial-quote" aria-hidden="true">&ldquo;</span>
            <blockquote>As a parent, knowing that there is an organization in our community that truly listens to us and fights for our families means everything. OEPA does not just talk about change, they make it happen with us.</blockquote>
            <div class="testimonial-author">
              <div class="testimonial-avatar">R</div>
              <div>
                <div class="testimonial-name">Rosa M.</div>
                <div class="testimonial-role">EPA Resident and Parent Leader</div>
              </div>
            </div>
          </div>

          <div class="testimonial-card">
            <span class="testimonial-quote" aria-hidden="true">&ldquo;</span>
            <blockquote>The mental health outreach partnership reached my family when we needed it most. Culturally responsive care in our own language, in our own community. That is what real equity looks like.</blockquote>
            <div class="testimonial-author">
              <div class="testimonial-avatar">S</div>
              <div>
                <div class="testimonial-name">Sione K.</div>
                <div class="testimonial-role">Community Member</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section" style="background: var(--color-surface-2);">
      <div class="container">
        <div class="reveal">
          <span class="section-label">Impact Stories</span>
          <h2 class="section-title">When the Community Leads</h2>
          <p class="section-desc">Behind every program metric is a story of resident leadership, persistence, and shared progress.</p>
        </div>
        <div class="story-grid reveal-children">
          <article class="story-card">
            <div class="story-card-body">
              <div class="story-card-meta">
                <span>EARN</span><span>2024</span>
              </div>
              <h3>From SEP to City Hall</h3>
              <p>A 17 year old SEP intern placed in a city department turned a summer placement into a year round role and now leads youth engagement for a regional public agency.</p>
            </div>
          </article>
          <article class="story-card">
            <div class="story-card-body">
              <div class="story-card-meta">
                <span>SAFE</span><span>2024</span>
              </div>
              <h3>A Block Reclaimed</h3>
              <p>Residents on a single block, organized through the Crime Reduction Task Force, partnered with the city to redesign a corner that had become a hot spot for harm. Today it hosts the neighborhood block party.</p>
            </div>
          </article>
          <article class="story-card">
            <div class="story-card-body">
              <div class="story-card-meta">
                <span>LEARN</span><span>2023</span>
              </div>
              <h3>The First in the Family</h3>
              <p>Through LEARN persistence coaching, a first generation college student navigated financial aid appeals, a major change, and family caretaking responsibilities to graduate on time.</p>
            </div>
          </article>
          <article class="story-card">
            <div class="story-card-body">
              <div class="story-card-meta">
                <span>EPAPMHO</span><span>2024</span>
              </div>
              <h3>Care in Mother Tongue</h3>
              <p>An EPAPMHO outreach worker met a grieving Tongan family at a community gathering. Months later, the family is anchored in a peer circle and connected to ongoing clinical support.</p>
            </div>
          </article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="cta-band reveal">
          <div>
            <h3>Have a story to share?</h3>
            <p>Community testimony is how our work travels. If OEPA has been part of your story, we would be honored to hear it.</p>
          </div>
          <div class="cta-band-actions">
            <a href="./contact.html" class="btn btn-primary">Share Your Story</a>
          </div>
        </div>
      </div>
    </section>
'''


def get_involved_body():
    hero = page_hero(
        eyebrow="Get Involved",
        h1="Join the Movement",
        sub="Every act of solidarity strengthens our community. There are many ways to be part of the change.",
        crumbs=[("index.html", "Home"), ("", "Get Involved")]
    )
    return hero + '''
    <section class="section">
      <div class="container">
        <div class="teaser-grid reveal-children">

          <div class="teaser">
            <h3>Volunteer</h3>
            <p>Become a community mentor, tutor a young person, support a community event, or join a task force. Volunteers are the lifeblood of our programs and the strongest signal that this work belongs to all of us.</p>
            <a href="./contact.html" class="teaser-link">Become a Volunteer <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></a>
          </div>

          <div class="teaser">
            <h3>Donate</h3>
            <p>Your contribution directly funds youth employment, education, safety programs, and mental health outreach. Every dollar stays in our community, sponsored by neighbors who believe in resident led change.</p>
            <a href="./contact.html" class="teaser-link">Make a Gift <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></a>
          </div>

          <div class="teaser">
            <h3>Attend Events</h3>
            <p>Come to community gatherings, town halls, and celebrations. Your presence builds power. Sign up for our newsletter to get invitations to public events, workshops, and SEP showcases.</p>
            <a href="./contact.html" class="teaser-link">See Upcoming Events <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></a>
          </div>

          <div class="teaser">
            <h3>Partner With Us</h3>
            <p>Schools, employers, faith institutions, public agencies, and funders. We collaborate widely with partners who share our commitment to resident leadership and equitable outcomes for East Palo Alto.</p>
            <a href="./contact.html" class="teaser-link">Start a Partnership <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></a>
          </div>

        </div>
      </div>
    </section>

    <section class="section" style="background: var(--color-surface-2);">
      <div class="container">
        <div class="reveal">
          <span class="section-label">Where Your Support Goes</span>
          <h2 class="section-title">Funding Real Programs, Real People</h2>
          <p class="section-desc">A snapshot of the kinds of impact your gifts and volunteer hours unlock.</p>
        </div>
        <div class="feature-grid cols-3 reveal-children">
          <div class="feature">
            <div class="feature-icon">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
            </div>
            <h3>$250</h3>
            <p>Sponsors one week of an SEP youth placement, including wages and mentorship support.</p>
          </div>
          <div class="feature tone-secondary">
            <div class="feature-icon">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>
            </div>
            <h3>$500</h3>
            <p>Funds a semester of after school enrichment for one student, including books and materials.</p>
          </div>
          <div class="feature tone-accent">
            <div class="feature-icon">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
            </div>
            <h3>$1,000</h3>
            <p>Underwrites a community safety event or supports two months of outreach worker hours.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="cta-section">
      <div class="container" style="text-align: center;">
        <div class="reveal">
          <h2 class="section-title">Ready to Get Started?</h2>
          <p class="section-desc" style="margin-inline: auto;">Reach out and tell us how you would like to plug in. Our team will respond within two business days.</p>
          <div style="margin-top: var(--space-8); display: flex; gap: var(--space-3); justify-content: center; flex-wrap: wrap;">
            <a href="./contact.html" class="btn" style="background: #fff; color: var(--color-primary); font-weight: 700;">Contact Us</a>
            <a href="mailto:info@1epa.org" class="btn btn-outline" style="border-color: rgba(255,255,255,0.4); color: #fff;">Email info@1epa.org</a>
          </div>
        </div>
      </div>
    </section>
'''


def contact_body():
    hero = page_hero(
        eyebrow="Contact",
        h1="Get In Touch",
        sub="We are always here for our community. Reach out, stop by, or connect with us online.",
        crumbs=[("index.html", "Home"), ("", "Contact")]
    )
    return hero + '''
    <section class="section">
      <div class="container">
        <div class="contact-grid">
          <div class="contact-info reveal">

            <div class="contact-item">
              <div class="contact-item-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
              </div>
              <div>
                <h3>Visit Us</h3>
                <p>763 Green Street<br>East Palo Alto, CA 94303</p>
              </div>
            </div>

            <div class="contact-item">
              <div class="contact-item-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
              </div>
              <div>
                <h3>Call Us</h3>
                <p><a href="tel:+16503307462">(650) 330 7462</a></p>
              </div>
            </div>

            <div class="contact-item">
              <div class="contact-item-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
              </div>
              <div>
                <h3>Email Us</h3>
                <p><a href="mailto:info@1epa.org">info@1epa.org</a></p>
              </div>
            </div>

            <div class="contact-item">
              <div class="contact-item-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
              </div>
              <div>
                <h3>Office Hours</h3>
                <p>Monday to Friday<br>9:00 AM to 5:00 PM</p>
              </div>
            </div>

            <div class="contact-item">
              <div class="contact-item-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>
              </div>
              <div>
                <h3>Online</h3>
                <p><a href="https://oneepa.org" target="_blank" rel="noopener noreferrer">oneepa.org</a> &bull; <a href="https://1epa.org" target="_blank" rel="noopener noreferrer">1epa.org</a></p>
              </div>
            </div>

          </div>

          <div class="reveal">
            <h2 class="section-title" style="font-size: var(--text-xl); margin-bottom: var(--space-2);">Send Us a Message</h2>
            <p class="section-desc" style="margin-bottom: var(--space-6);">Tell us how we can help and we will respond within two business days.</p>
            <form class="contact-form" data-contact-form novalidate>
              <div class="form-row">
                <div class="form-field">
                  <label for="cf-first">First Name</label>
                  <input id="cf-first" name="firstName" type="text" required autocomplete="given-name">
                </div>
                <div class="form-field">
                  <label for="cf-last">Last Name</label>
                  <input id="cf-last" name="lastName" type="text" required autocomplete="family-name">
                </div>
              </div>
              <div class="form-field">
                <label for="cf-email">Email</label>
                <input id="cf-email" name="email" type="email" required autocomplete="email">
              </div>
              <div class="form-field">
                <label for="cf-topic">What is this about?</label>
                <select id="cf-topic" name="topic">
                  <option>General inquiry</option>
                  <option>Volunteer interest</option>
                  <option>Donation question</option>
                  <option>Partnership opportunity</option>
                  <option>Program enrollment</option>
                  <option>Media or press</option>
                </select>
              </div>
              <div class="form-field">
                <label for="cf-message">Message</label>
                <textarea id="cf-message" name="message" required></textarea>
              </div>
              <button type="submit" class="btn btn-primary form-submit">Send Message</button>
              <p data-form-status role="status" aria-live="polite" style="font-size: var(--text-sm); margin-top: var(--space-2);"></p>
            </form>
          </div>
        </div>
      </div>
    </section>

    <section class="section" style="background: var(--color-surface-2); padding-top: 0;">
      <div class="container">
        <div class="contact-map reveal" style="min-height: 420px;">
          <iframe
            title="Map showing One East Palo Alto location at 763 Green Street, East Palo Alto, CA 94303"
            src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3165.5!2d-122.1405!3d37.4605!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x808fbb0d85e0e8c5%3A0x0!2sGreen+St%2C+East+Palo+Alto%2C+CA+94303!5e0!3m2!1sen!2sus!4v1700000000000!5m2!1sen!2sus"
            width="600"
            height="420"
            loading="lazy"
            referrerpolicy="no-referrer-when-downgrade"
            allowfullscreen>
          </iframe>
        </div>
      </div>
    </section>
'''


# ---------------- generate ----------------

PAGES = [
    ("index.html", "One East Palo Alto | Building Power in East Palo Alto",
     "One East Palo Alto serves youth and families, advocates for racial justice and equity, and promotes systems change in East Palo Alto, CA. 25 years of community leadership.",
     "home", index_body()),
    ("about.html", "About | One East Palo Alto",
     "Our story, mission, vision, values, and leadership. By the community, for the community since 2000.",
     "about", about_body()),
    ("programs.html", "Programs | One East Palo Alto",
     "EARN, LEARN, SAFE, and the EPA Partnership for Mental Health Outreach. Programs that build power in East Palo Alto.",
     "programs", programs_body()),
    ("earn.html", "EARN | One East Palo Alto",
     "EARN is OEPA's economic advancement and workforce development program, anchored by the Sponsored Employment Program.",
     "earn", earn_body()),
    ("learn.html", "LEARN | One East Palo Alto",
     "LEARN provides educational support, after school enrichment, college advising, and parent leadership development for East Palo Alto families.",
     "learn", learn_body()),
    ("safe.html", "SAFE | One East Palo Alto",
     "SAFE is community led safety and youth violence prevention work, including the East Palo Alto Crime Reduction Task Force.",
     "safe", safe_body()),
    ("mental-health.html", "Mental Health Outreach | One East Palo Alto",
     "EPAPMHO provides culturally responsive mental health outreach in partnership with El Concilio, Free At Last, and Pacific Tonga.",
     "mental-health", mental_health_body()),
    ("community.html", "Community Voices | One East Palo Alto",
     "Stories from neighbors, testimonials, and impact stories from a quarter century of resident led work in East Palo Alto.",
     "community", community_body()),
    ("get-involved.html", "Get Involved | One East Palo Alto",
     "Volunteer, donate, attend events, or partner with One East Palo Alto. Many ways to be part of the change.",
     "get-involved", get_involved_body()),
    ("contact.html", "Contact | One East Palo Alto",
     "Visit, call, or write to One East Palo Alto at 763 Green Street, East Palo Alto, CA 94303. We respond within two business days.",
     "contact", contact_body()),
]


def main():
    for filename, title, description, active_key, body in PAGES:
        # No additional schema on most pages; could add ContactPage / AboutPage later
        schema_extra = ""
        if active_key == "contact":
            schema_extra = '''
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "ContactPage",
    "name": "Contact One East Palo Alto",
    "url": "https://oneepa.org/contact.html"
  }
  </script>'''
        elif active_key == "about":
            schema_extra = '''
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "AboutPage",
    "name": "About One East Palo Alto",
    "url": "https://oneepa.org/about.html"
  }
  </script>'''

        html = page_shell(title=title, description=description, active_key=active_key, body=body, schema_extra=schema_extra)
        out_path = OUT_DIR / filename
        out_path.write_text(html, encoding="utf-8")
        print(f"Wrote {filename} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
