// Decap CMS GitHub OAuth callback: exchanges the code and posts the token
// back to the admin window using Decap's message format.
export async function onRequestGet({ request, env }) {
  const url = new URL(request.url);
  const code = url.searchParams.get('code');
  const fail = (msg) => new Response(`OAuth error: ${msg}`, { status: 400 });
  if (!code) return fail('missing code');
  const res = await fetch('https://github.com/login/oauth/access_token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
    body: JSON.stringify({
      client_id: env.OAUTH_GITHUB_CLIENT_ID,
      client_secret: env.OAUTH_GITHUB_CLIENT_SECRET,
      code,
      redirect_uri: `${url.origin}/oauth/callback`
    })
  });
  const data = await res.json();
  if (!data.access_token) return fail(data.error_description || 'no token');
  const payload = JSON.stringify({ token: data.access_token, provider: 'github' });
  const html = `<!doctype html><script>
    (function () {
      function receiveMessage(e) {
        window.opener.postMessage('authorization:github:success:${payload}', e.origin);
        window.removeEventListener('message', receiveMessage, false);
      }
      window.addEventListener('message', receiveMessage, false);
      window.opener.postMessage('authorizing:github', '*');
    })();
  </script><p>Login complete. You can close this window.</p>`;
  return new Response(html, { headers: { 'Content-Type': 'text/html' } });
}
