#include <ESP8266WiFi.h>
#include <ESP8266WebServer.h>
#include <DNSServer.h>

// Access Point credentials
const char* ssid = "Attendance_System";
const char* password = "12345678";

// Laptop IP running Flask server
const char* laptopIP = "192.168.4.2";

ESP8266WebServer server(80);
DNSServer dnsServer;

// Function to redirect all requests
void handleRedirect() {

  String redirectURL = "http://";
  redirectURL += laptopIP;
  redirectURL += ":5000";

  server.sendHeader("Location", redirectURL, true);
  server.send(302, "text/plain", "Redirecting...");

  Serial.print("Redirected to: ");
  Serial.println(redirectURL);
}

void setup() {

  Serial.begin(115200);
  delay(1000);

  // Start ESP8266 Access Point
  WiFi.softAP(ssid, password);

  IPAddress apIP = WiFi.softAPIP();

  Serial.println();
  Serial.println("================================");
  Serial.println("ESP8266 Captive Portal Started");
  Serial.print("AP IP Address: ");
  Serial.println(apIP);
  Serial.println("================================");

  // Start DNS server
  dnsServer.start(53, "*", apIP);

  // Redirect all pages
  server.on("/", handleRedirect);
  server.onNotFound(handleRedirect);

  // Start web server
  server.begin();

  Serial.println("Web Server Started");
}

void loop() {

  // Handle DNS requests
  dnsServer.processNextRequest();

  // Handle HTTP requests
  server.handleClient();
}