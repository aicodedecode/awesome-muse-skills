import { BP } from '../lib/basePath';
import type { Metadata } from 'next';
import { Inter, Fraunces } from 'next/font/google';
import './globals.css';
import Analytics from './components/Analytics';

const inter = Inter({ subsets: ['latin'], variable: '--font-body' });
const fraunces = Fraunces({
  subsets: ['latin'],
  variable: '--font-display',
  style: ['normal', 'italic'],
});

export const metadata: Metadata = {
  metadataBase: new URL('https://aicodedecode.github.io/awesome-muse-skills/'),
  title: {
    default: 'Awesome Muse Skills — 3,485 agent skills for Meta’s Muse',
    template: '%s · Awesome Muse Skills',
  },
  description:
    'A community catalog of 3,485 Muse-first agent skills in portable SKILL.md format — 950 originals written from scratch plus 2,535 curated open-source imports. Browse, search, and use them in seconds. Free and open source (MIT).',
  openGraph: {
    title: 'Awesome Muse Skills',
    description:
      '3,485 agent skills for Meta’s Muse — browse, search, read the full skill on the site, copy it, and paste it into chat.',
    type: 'website',
  },
};

const REPO = 'https://github.com/aicodedecode/awesome-muse-skills';

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className={`${inter.variable} ${fraunces.variable}`}>
      <body>
        <div className="ambient" aria-hidden="true">
          <div className="wash w1" />
          <div className="wash w2" />
          <div className="wash w3" />
          <div className="dots" />
        </div>
        <header className="nav">
          <div className="container nav-inner">
            <a href={BP || "/"} className="brand">
              <span className="brand-mark" aria-hidden="true">
                ✦
              </span>
              Awesome Muse Skills
            </a>
            <nav className="nav-links" aria-label="Primary">
              <a href={`${BP}/skills`}>Catalog</a>
              <a href={`${BP}/#how`}>How it works</a>
              <a href={`${BP}/#faq`}>FAQ</a>
              <a
                href="https://github.com/sponsors/aicodedecode"
                target="_blank"
                rel="noreferrer"
              >
                ♥ Sponsor
              </a>
              <a
                href={REPO}
                target="_blank"
                rel="noreferrer"
                className="btn btn-ghost btn-sm"
              >
                GitHub
              </a>
            </nav>
          </div>
        </header>
        <Analytics />
        <main>{children}</main>
        <footer>
          <div className="container">
            <div className="foot-inner">
              <div className="foot-brand">
                <a href={BP || "/"} className="brand">
                  <span className="brand-mark" aria-hidden="true">
                    ✦
                  </span>
                  Awesome Muse Skills
                </a>
                <p>
                  A community catalog of agent skills for Meta&rsquo;s Muse
                  personal assistant. 950 skills written from scratch, plus
                  2,535 curated open-source imports republished with
                  attribution. Free and open source under the MIT license. Built by Abhit Tomar, founder of museaicodes.com.
                </p>
              </div>
              <nav className="foot-links" aria-label="Footer">
                <a href={`${BP}/skills`}>Catalog</a>
                <a href={`${BP}/#how`}>How it works</a>
                <a href={`${BP}/#faq`}>FAQ</a>
                <a href={REPO} target="_blank" rel="noreferrer">
                  GitHub
                </a>
                <a href="https://github.com/sponsors/aicodedecode" target="_blank" rel="noreferrer">
                  ♥ Sponsor
                </a>
                <a href="https://www.museaicodes.com" target="_blank" rel="noreferrer">
                  museaicodes.com
                </a>
              </nav>
              <p className="foot-note">
                Unofficial community project. Not affiliated with, endorsed by,
                or sponsored by Meta. &ldquo;Muse&rdquo; is a trademark of Meta
                Platforms, Inc.
              </p>
            </div>
          </div>
        </footer>
      </body>
    </html>
  );
}
