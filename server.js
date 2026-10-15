// A tiny web server. Run `node server.js`, then open http://localhost:3000 in Simple Browser.
const http = require("node:http");

const port = 3000;
let visits = 0;

const server = http.createServer((request, response) => {
  visits += 1;
  response.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
  response.end(`<!doctype html>
<meta name="viewport" content="width=device-width, initial-scale=1">
<body style="font-family: -apple-system, sans-serif; padding: 2rem">
  <h1>Hello from Cove</h1>
  <p>This page is served by Node.js running on your device.</p>
  <p>Visits: ${visits}</p>
</body>`);
});

server.listen(port, () => {
  console.log(`Serving on http://localhost:${port} (press Ctrl+C to stop)`);
});
