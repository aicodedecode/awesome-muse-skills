import Link from 'next/link';
import type { SkillBase } from '../../lib/skills';

export default function SkillCard({
  skill,
  basePath = '/skills',
  label,
}: {
  skill: SkillBase;
  basePath?: string;
  label?: string;
}) {
  return (
    <Link href={`${basePath}/${skill.name}`} className="skill-card">
      <span className="skill-tag">{label ?? skill.category}</span>
      <h3>{skill.name}</h3>
      <p>{skill.description}</p>
      <span className="go">
        View skill <span aria-hidden="true">→</span>
      </span>
    </Link>
  );
}
