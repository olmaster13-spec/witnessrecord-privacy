// One address for the whole site. Every other copy (the retired domains, the
// www host, the workers.dev address and plain http) answers with a permanent
// redirect to https://witnesscamera.com, path and query kept. Google had picked
// the http copy of some pages as the original and dropped the https one.
// Everything else is served from the static files.
const HOST = "witnesscamera.com";
const OTHER_HOSTS = new Set([
  "www.witnesscamera.com",
  "witnessrecord.app",
  "www.witnessrecord.app",
  "witnessrecord.olmaster13.workers.dev",
]);

// Pages merged into another page. Old address: new address.
const MOVED = new Map([
  ["/record-iphone-screen-off", "/record-screen-off"],
]);

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const plainHttp = url.hostname === HOST && url.protocol === "http:";
    const movedTo = MOVED.get(url.pathname.replace(/(\.html|\/)$/, ""));
    if (movedTo) url.pathname = movedTo;
    if (movedTo || plainHttp || OTHER_HOSTS.has(url.hostname)) {
      url.protocol = "https:";
      url.hostname = HOST;
      url.port = "";
      return Response.redirect(url.toString(), 301);
    }
    return env.ASSETS.fetch(request);
  },
};
