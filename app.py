
from flask import Flask, render_template_string, request

app = Flask(__name__)

vpcs = {
    "VPC-A": {
        "cidr": "10.10.0.0/16",
        "subnets": ["10.10.1.0/24", "10.10.2.0/24"],
        "instances": ["Bastion Host - 10.10.1.10",
                      "App-A - 10.10.2.10"]
    },
    "VPC-B": {
        "cidr": "10.20.0.0/16",
        "subnets": ["10.20.1.0/24"],
        "instances": ["App-B - 10.20.1.10"]
    }
}

peering_active = True
firewall_allowed = True

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>AWS VPC Peering Simulator</title>
<style>
body {
    background:#0f172a;
    color:white;
    font-family:Arial;
    margin:0;
    padding:25px;
}
h1 {
    text-align:center;
    color:#38bdf8;
}
.subtitle {
    text-align:center;
    color:#cbd5e1;
}
.container {
    display:flex;
    justify-content:center;
    flex-wrap:wrap;
    gap:25px;
    margin-top:30px;
}
.card {
    background:#1e293b;
    padding:25px;
    border-radius:15px;
    width:300px;
}
h2 {color:#38bdf8;}
.item {
    background:#334155;
    padding:12px;
    margin:10px 0;
    border-radius:8px;
}
.connection {
    text-align:center;
    color:#facc15;
    font-size:22px;
    margin:30px;
}
button {
    background:#0284c7;
    color:white;
    border:0;
    padding:13px 20px;
    border-radius:8px;
    cursor:pointer;
    margin:7px;
}
button:hover {background:#0369a1;}
.result {
    background:#1e293b;
    padding:20px;
    margin:20px auto;
    border-radius:12px;
    max-width:650px;
    text-align:center;
}
.green {color:#4ade80;}
.red {color:#f87171;}
</style>
</head>

<body>

<h1>AWS VPC PEERING SIMULATOR</h1>
<p class="subtitle">
Cloud Networking | Local Educational Simulation
</p>

<div class="container">

<div class="card">
<h2>VPC-A</h2>
<p>CIDR: 10.10.0.0/16</p>
<div class="item">Public Subnet<br>10.10.1.0/24</div>
<div class="item">Private Subnet<br>10.10.2.0/24</div>
<div class="item">Bastion Host<br>10.10.1.10</div>
<div class="item">App-A<br>10.10.2.10</div>
</div>

<div class="card">
<h2>VPC-B</h2>
<p>CIDR: 10.20.0.0/16</p>
<div class="item">Private Subnet<br>10.20.1.0/24</div>
<div class="item">App-B<br>10.20.1.10</div>
</div>

</div>

<div class="connection">
VPC-A ⇄ VPC PEERING ⇄ VPC-B
</div>

<div class="result">
<h2>Connection Status</h2>
<p>{{ "ACTIVE" if peering else "INACTIVE" }}</p>
<p>Firewall: {{ "ALLOWED" if firewall else "BLOCKED" }}</p>

<form action="/test" method="post">
<button>Test Connectivity</button>
</form>

<form action="/toggle" method="post">
<button name="action" value="peering">Toggle Peering</button>
<button name="action" value="firewall">Toggle Firewall</button>
</form>

{% if result %}
<h3 class="{{ 'green' if success else 'red' }}">{{ result }}</h3>
{% endif %}
</div>

<div class="result">
<h2>Routing Table</h2>
<p>10.10.0.0/16 → VPC-A</p>
<p>10.20.0.0/16 → VPC-B via Peering</p>
</div>

<div class="result">
<h2>Project Information</h2>
<p>Technology: Python + Flask</p>
<p>Project: AWS VPC Peering Simulator</p>
<p>Mode: Local Simulation</p>
</div>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        HTML,
        peering=peering_active,
        firewall=firewall_allowed,
        result=None,
        success=False
    )

@app.route("/test", methods=["POST"])
def test():
    success = peering_active and firewall_allowed

    if success:
        result = "SUCCESS: Simulated VPC connectivity is available!"
    elif not peering_active:
        result = "FAILED: VPC Peering is inactive."
    else:
        result = "BLOCKED: Firewall rules deny connectivity."

    return render_template_string(
        HTML,
        peering=peering_active,
        firewall=firewall_allowed,
        result=result,
        success=success
    )

@app.route("/toggle", methods=["POST"])
def toggle():
    global peering_active, firewall_allowed

    action = request.form.get("action")

    if action == "peering":
        peering_active = not peering_active
    elif action == "firewall":
        firewall_allowed = not firewall_allowed

    return render_template_string(
        HTML,
        peering=peering_active,
        firewall=firewall_allowed,
        result="Configuration updated.",
        success=True
    )

if __name__ == "__main__":
    app.run(debug=True)