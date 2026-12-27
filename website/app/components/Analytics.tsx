/**
 * Analytics-ready placeholder — no ID is hard-coded.
 * Set ONE of these at build time (GitHub Actions vars / Vercel env):
 *   NEXT_PUBLIC_GA_ID=G-XXXXXXXXXX          (Google Analytics 4, free)
 *   NEXT_PUBLIC_PLAUSIBLE_DOMAIN=aicodedecode.github.io  (Plausible, paid/hosted)
 * With neither set, this renders nothing and no tracking runs.
 */
export default function Analytics() {
  const gaId = process.env.NEXT_PUBLIC_GA_ID;
  const plausibleDomain = process.env.NEXT_PUBLIC_PLAUSIBLE_DOMAIN;
  return (
    <>
      {gaId ? (
        <>
          <script async src={`https://www.googletagmanager.com/gtag/js?id=${gaId}`} />
          <script
            dangerouslySetInnerHTML={{
              __html: `window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','${gaId}');`,
            }}
          />
        </>
      ) : null}
      {plausibleDomain ? (
        <script defer data-domain={plausibleDomain} src="https://plausible.io/js/script.js" />
      ) : null}
    </>
  );
}
