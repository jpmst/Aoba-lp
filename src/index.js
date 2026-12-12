// あおば中央法務不動産 チラシ・DM用ページ
// ページはそのまま返し、DM・チラシのQRから開かれたときだけ
// Google Apps Script（スプレッドシート記録＋メール通知）へ知らせる。
// 通知先URLは Cloudflare の Secret「NOTIFY_URL」に入れる（このリポジトリは公開なので、ここには書かない）。

const BOT = /bot|crawl|spider|slurp|facebookexternalhit|twitterbot|slackbot|discordbot|whatsapp|skypeuripreview|google-?read|headless|curl|wget|python|go-http/i;

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const src = url.searchParams.get("utm_source");
    const ua = request.headers.get("user-agent") || "";

    if (request.method === "GET" && (src === "dm" || src === "flyer") && env.NOTIFY_URL && !BOT.test(ua)) {
      const body = {
        page: url.pathname.split("/").filter(Boolean)[0] || "top",
        campaign: url.searchParams.get("utm_campaign") || "",
        source: src,
        ua: ua.slice(0, 200),
        country: (request.cf && request.cf.country) || "",
        city: (request.cf && request.cf.city) || "",
      };
      ctx.waitUntil(
        fetch(env.NOTIFY_URL, {
          method: "POST",
          headers: { "content-type": "application/json" },
          body: JSON.stringify(body),
          redirect: "follow",
        }).catch(() => {})
      );
    }
    return env.ASSETS.fetch(request);
  },
};
