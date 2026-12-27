import Reveal from './Reveal';
import SkillCard from './SkillCard';
import { getSkill, getImportedSkill, type SkillBase } from '../../lib/skills';

// Demand-led featured list (Dec 2026): most searched/installed workflows,
// matched to this catalog. Imports are labelled and attributed, never
// presented as ours.
const MOST_USED: { name: string; imported?: boolean; label: string }[] = [
  { name: 'skill-first-router', label: 'Original · most-used category' },
  { name: 'frontend-design', imported: true, label: 'Curated import · licence in folder' },
  { name: 'web-design-guidelines', imported: true, label: 'Curated import · author: Vercel' },
  { name: 'react-best-practices', label: 'Original' },
  { name: 'planning', label: 'Original' },
  { name: 'tdd-pro', label: 'Original' },
  { name: 'remotion-best-practices', imported: true, label: 'Curated import · author: remotion-dev' },
  { name: 'seo-site-auditor', label: 'Original' },
  { name: 'copywriter', label: 'Original' },
  { name: 'skill-creator', label: 'Original' },
  { name: 'supabase-pro', label: 'Original' },
  { name: 'threejs-for-the-web', label: 'Original · new' },
];

const NEW_COMMUNITY = [
  'muse-memory',
  'skill-catalog-health-check',
  'browser-game-prototype',
  'github-profile-diy',
  'chess-analyzer',
  'salon-no-show-deposit',
  'study-planner',
];

function resolve(entry: (typeof MOST_USED)[number]) {
  const skill: SkillBase | undefined = entry.imported
    ? getImportedSkill(entry.name)
    : getSkill(entry.name);
  return skill ? { ...entry, skill } : undefined;
}

export default function FeaturedSkills() {
  const mostUsed = MOST_USED.map(resolve).filter((s) => s !== undefined);
  const community = NEW_COMMUNITY.map((name) => getSkill(name)).filter(
    (s) => s !== undefined
  );

  return (
    <>
      <section className="section" id="featured">
        <div className="container">
          <Reveal>
            <div className="section-head">
              <div className="section-kicker">Most used</div>
              <h2 className="section-title">Start here</h2>
              <p className="section-sub">
                The workflows people search for and install most, matched to
                this catalog. Originals are written here; curated imports are
                pinned, attributed snapshots — not ours.
              </p>
            </div>
          </Reveal>
          <div className="skill-grid">
            {mostUsed.map((s, i) => (
              <Reveal key={`${s!.name}-${s!.imported ? 'import' : 'original'}`} delay={Math.min(i, 5) * 80}>
                <SkillCard
                  skill={s!.skill}
                  label={s!.label}
                  basePath={s!.imported ? '/skills/imported' : '/skills'}
                />
              </Reveal>
            ))}
          </div>
        </div>
      </section>
      <section className="section" id="new-community">
        <div className="container">
          <Reveal>
            <div className="section-head">
              <div className="section-kicker">New &amp; community</div>
              <h2 className="section-title">Fresh from contributors</h2>
              <p className="section-sub">
                Newest additions and community highlights, kept separate from
                the demand-led list above.
              </p>
            </div>
          </Reveal>
          <div className="skill-grid">
            {community.map((s, i) => (
              <Reveal key={s!.name} delay={Math.min(i, 5) * 80}>
                <SkillCard skill={s!} label="Original · community" />
              </Reveal>
            ))}
          </div>
        </div>
      </section>
    </>
  );
}
