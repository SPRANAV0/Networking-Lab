<h1 align="center">Networking Assignments</h1>

<p align="center">
  A collection of Python-based networking lab exercises covering socket programming and low-level communication protocol simulation (UART, SPI, I2C).
</p>

<hr>

<h2>📂 Repository Structure</h2>

<pre>
Networking_Assignments/
│
├── Socket_Programming/
│   ├── ex1/   → Basic socket creation
│   ├── ex2/   → Hostname & IP resolution
│   ├── ex3-4/ → TCP server & client connection
│   ├── ex5-6/ → Message send/receive between client & server
│   ├── ex7/   → Continuous communication with exit condition
│   ├── ex8/   → Word count over a socket connection
│   ├── ex9/   → Simple calculator over sockets
│   └── ex10/  → Multi-client server handling
│
├── CommunicationProtocolSimulation/
│   ├── UART/  → Frame generation, parity, error injection, packet logging
│   ├── SPI/   → Master-slave communication, multi-slave, CRC, analyzer
│   └── I2C/   → Master-slave, register devices, EEPROM, arbitration
│
└── Network Socket Programming - Test Cases.xlsx
</pre>

<h2>🚀 Getting Started</h2>

<h3>Prerequisites</h3>
<ul>
  <li>Python 3.x</li>
</ul>

<h3>Running Socket Programs</h3>
<p>Each exercise under <code>Socket_Programming</code> has a server/client pair (or a single script). Run the server first, then the client, in separate terminals:</p>

<pre><code>python server.py
python client.py
</code></pre>

<h3>Running Protocol Simulations</h3>
<p>Each script under <code>CommunicationProtocolSimulation</code> is standalone and can be run directly:</p>

<pre><code>python q1_uart_transmitter.py
</code></pre>

<h2>🧩 Topics Covered</h2>
<ul>
  <li><b>Socket Programming</b> – TCP client-server communication, hostname/IP resolution, multi-client handling</li>
  <li><b>UART</b> – Frame construction, parity checking, error injection, packet logging, verification</li>
  <li><b>SPI</b> – Master-slave data transfer, multi-slave selection, CRC verification, bus analysis</li>
  <li><b>I2C</b> – Master-slave communication, register-based devices, EEPROM simulation, bus arbitration</li>
</ul>

<h2>📄 Test Documentation</h2>
<p><code>Network Socket Programming - Test Cases.xlsx</code> contains the test case documentation for the socket programming exercises.</p>

<hr>

<p align="center"><i>Maintained as part of ongoing networking and QA practice assignments.</i></p>
