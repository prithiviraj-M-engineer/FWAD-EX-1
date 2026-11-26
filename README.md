
EX-1 Developing a Simple Webserver

Date:

AIM:

To develop a simple webserver to serve html pages and display the Windows Specifications of your Laptop.

DESIGN STEPS:

Step 1:
HTML content creation.

Step 2:
Design of webserver workflow.

Step 3:
Implementation using Python code.

Step 4:
Import the necessary modules.

Step 5:
Define a custom request handler.

Step 6:
Start an HTTP server on a specific port.

Step 7:
Run the Python script to serve web pages.

Step 8:
Serve the HTML pages.

Step 9:
Start the server script and check for errors.

Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

PROGRAM:
```
index.html

<!DOCTYPE html>
<html>
<head>
    <title>My Laptop Specifications</title>

    <style>
        body {
            font-family: Arial;
            background: #f2f4f8;
            text-align: center;
            padding: 40px;
        }

        .container {
            background: white;
            padding: 30px;
            max-width: 600px;
            margin: auto;
            border-radius: 12px;
        }

        h1 {
            color: #2563eb;
        }

        .info {
            background: #eef2ff;
            padding: 15px;
            margin: 12px;
            border-radius: 8px;
            text-align: left;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>My Laptop Specifications</h1>
    <p>Windows System Information</p>

    <div id="specifications">
        Loading system information...
    </div>

</div>

<script>
fetch("/specs")
.then(response => response.json())
.then(data => {

    let output = "";

    for (let key in data) {
        output += `
            <div class="info">
                <b>${key}:</b> ${data[key]}
            </div>
        `;
    }

    document.getElementById("specifications").innerHTML = output;

});
</script>

</body>
</html>




sever.py

import http.server
import socketserver
import json
import platform
import os

PORT = 8000

class MyHandler(http.server.SimpleHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/specs":

            specs = {
                "Operating System": platform.system(),
                "Windows Version": platform.version(),
                "Processor": platform.processor(),
                "Machine Architecture": platform.machine(),
                "Computer Name": platform.node(),
                "Python Version": platform.python_version()
            }

            # Get RAM information using Windows command
            try:
                import subprocess

                result = subprocess.check_output(
                    ["powershell", "-NoProfile", "-Command",
                     "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"],
                    text=True
                )

                ram = round(int(result.strip()) / (1024 ** 3), 2)
                specs["Installed RAM"] = str(ram) + " GB"

            except Exception:
                specs["Installed RAM"] = "Not Available"

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            self.wfile.write(json.dumps(specs).encode())

        else:
            super().do_GET()


with socketserver.TCPServer(("", PORT), MyHandler) as server:

    print("Server started successfully!")
    print(f"Open http://127.0.0.1:{PORT}")

    server.serve_forever()

```

OUTPUT:
![alt text](<Screenshot (10).png>)

RESULT:

The program for implementing simple webserver is executed successfully.
