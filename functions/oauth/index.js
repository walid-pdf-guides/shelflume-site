// Decap CMS GitHub OAuth start (Cloudflare Pages Function).
// Requires Pages env vars OAUTH_GITHUB_CLIENT_ID / OAUTH_GITHUB_CLIENT_SECRET.
export async function onRequestGet({ request, env }) {
  const url = new URL(request.url);
  const redirectUri = `${url.origin}/oauth/callback`;
  const params = new URLSearchParams({
    client_id: env.OAUTH_GITHUB_CLIENT_ID,
    redirect_uri: redirectUri,
    scope: 'repo,user',
    state: crypto.randomUUID()
  });
  return Response.redirect(`https://github.com/login/oauth/authorize?${params}`, 302);
}
