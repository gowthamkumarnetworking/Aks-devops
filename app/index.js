const http = require('http');
const port = process.env.PORT || 3000;

http.createServer((req, res) => {
  res.writeHead(200, {'Content-Type': 'application/json'});
  res.end(JSON.stringify({
    message: 'Hello World from AKS!',
    pod: process.env.HOSTNAME,
    version: '1.0.0'
  }));
}).listen(port, () => console.log(`Running on port ${port}`));
