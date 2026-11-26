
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
