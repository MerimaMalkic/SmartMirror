import processing.serial.*;

Serial myPort;
byte[] inBuffer = new byte[32];

//Sensor
int testPM1CF1;
int testPM2CF1;
int testPM10CF1;
int test1, test2, test3;
int ff, pol, testbr2;

// --- Fonts + Layout ---
PFont font;
int s = 20;
int p  = 24;

// --- Date/Time ---
String M = "January";
String D = "Sunday";
float c, y, l, m, d, h;
int week;

// --- Weather ---
String[] wdata;
int weatherstatus;
int currentTemp = 0;

// --- Misc ---
int events = 0;
String event, when;
int currentcount = 104;
float push = 400;

void setup() {
  size(1280, 1020);
  font = createFont("Helvetica", 72);
  textFont(font, 52);

  printArray(Serial.list());
  myPort = new Serial(this, Serial.list()[1], 9600);
}

void draw() {
  background(0);
  fill(0);
  stroke(255);
  rect(10, 10, width - 20, height - 20);
  int texcol = 255;
  int fillcol = 0;

PImage Great = loadImage("Great.png");
PImage Ok = loadImage("Ok.png");
PImage Sensitive = loadImage("SensitiveBeware.png");
PImage Unhealthy = loadImage("Unhealthy.png");
PImage VeryUnhealthy = loadImage("VeryUnhealthy.png");
PImage Hazardous = loadImage("Hazardous.png");

 if (myPort.available() >= inBuffer.length) {
    myPort.readBytes(inBuffer);

    if (inBuffer[0] == 66 && inBuffer[1] == 77) {
      ff = 0;
      testbr2 = ((inBuffer[30] & 0xFF) << 8) + (inBuffer[31] & 0xFF);

      for (int i = 0; i < 30; i++) {
        ff += (inBuffer[i] < 0) ? (256 + inBuffer[i]) : inBuffer[i];
      }

      testPM1CF1  = ((inBuffer[4] & 0xFF) << 8) + (inBuffer[5] & 0xFF);
      testPM2CF1  = ((inBuffer[6] & 0xFF) << 8) + (inBuffer[7] & 0xFF);
      testPM10CF1 = ((inBuffer[8] & 0xFF) << 8) + (inBuffer[9] & 0xFF);

      if (ff != testbr2) {
        test1 = ((inBuffer[10] & 0xFF) << 8) + (inBuffer[11] & 0xFF);
        test2 = ((inBuffer[12] & 0xFF) << 8) + (inBuffer[13] & 0xFF);
        test3 = ((inBuffer[14] & 0xFF) << 8) + (inBuffer[15] & 0xFF);
      }
    }
  }

pol = testPM1CF1;
if(pol <= 50){
	image(Great,20,600);}
else if(pol <= 100){
	image(Ok,20,600);}
else if(pol <= 200){
	image(Sensitive,20,600);}
else if(pol <= 300){
	image(Unhealthy,20,600);}
else if(pol <= 400){
	image(VeryUnhealthy,20,600);}
else if(pol <= 500){
	image(Hazardous,20,600);}

weather();
println(mouseX, mouseY);
fill(texcol);
noStroke();
rectMode(CORNER);
textFont(font, 52);
float timeheight = 120;

if (hour() == 0) {
    text("12:" + nf(minute(), 2), s, timeheight);}
else if (hour() <= 12) {
    text(hour() + ":" + nf(minute(), 2), s, timeheight);}
else {
    text((hour() - 12) + ":" + nf(minute(), 2), s, timeheight);}

textFont(font, 30);
  text(nf(second(), 2), 170, timeheight);
textFont(font, 50);
  text(day() + " / " + M, 20, 200);

float tick = lerp(0,3,(second()*1.3));
stroke(255);
line(25,145,262,145);
noStroke();
rect(25+tick,141,10,10);

updateDate();
fill(255);
textSize(52);
text(D, 25, 60);
stroke(255);
}

void updateDate() {
  // --- Month name ---
  if (month() == 1)  M = "Januar";
  if (month() == 2)  M = "Februar";
  if (month() == 3)  M = "Mart";
  if (month() == 4)  M = "April";
  if (month() == 5)  M = "Maj";
  if (month() == 6)  M = "Juni";
  if (month() == 7)  M = "Juli";
  if (month() == 8)  M = "August";
  if (month() == 9)  M = "Septembar";
  if (month() == 10) M = "Oktobar";
  if (month() == 11) M = "Novembar";
  if (month() == 12) M = "Decembar";

  // --- Day of week ---
  c = 4;
  y = year() - 2000;
  l = floor(y / 4);
  d = day();

  if (month() == 1)  m = 3;
  if (month() == 2)  m = 6;
  if (month() == 3)  m = 6;
  if (month() == 4)  m = 2;
  if (month() == 5)  m = 4;
  if (month() == 6)  m = 0;
  if (month() == 7)  m = 2;
  if (month() == 8)  m = 5;
  if (month() == 9)  m = 1;
  if (month() == 10) m = 3;
  if (month() == 11) m = 6;
  if (month() == 12) m = 5;

  h = c + y + m + l + d;

  if (y % 4 == 0) week = (int)(h % 7 - 1);
  else week = (int)(h % 7);

  if (week == 1) D = "Nedjelja";
  if (week == 2) D = "Ponedjeljak";
  if (week == 3) D = "Utorak";
  if (week == 4) D = "Srijeda";
  if (week == 5) D = "Četvrtak";
  if (week == 6) D = "Petak";
  if (week == 7) D = "Subota";
}

void weather() {
  // --- Load data from AccuWeather ---
  wdata = loadStrings("https://www.accuweather.com/en/ba/tuzla/33327/weather-forecast/33327");
  String condit = wdata[210];
  println(condit);

  // --- Weather icons ---
  PImage Sunny = loadImage("Sunny.jpg");
  PImage PartlySunny = loadImage("PartlySunny.jpg");
  PImage PartlyCloudy = loadImage("PartlyCloudy.jpg");
  PImage Cloudy = loadImage("Cloudy.jpg");
  PImage Clear = loadImage("Clear.jpg");
  PImage LightRain = loadImage("LightRain.jpg");
  PImage Rain = loadImage("Rain.jpg");

  fill(255);
  textSize(p);

if (condit.contains("Cloudy")) {
    image(Cloudy, width-270, 200);
    text("Oblačno", width-250, 180);
  }
else if (condit.contains("Sunny")) {
    image(Sunny, width-270, 200);
    text("Sunčano", width-250, 180);
  }
else if (condit.contains("Partly cloudy") || condit.contains("Patchy clouds")) {
    image(PartlyCloudy, width-270, 200);
    text("Djelimično oblačno", width-300, 180);
  }
else if (condit.contains("Clear") || condit.contains("Mainly clear") || condit.contains("Clear to partly cloudy")) {
    image(Clear, width-270, 200);
    text("Vedro", width-230, 180);
  }
else if (condit.contains("Partly sunny")) {
    image(PartlySunny, width-270, 200);
    text("Pretežno sunčano", width-280, 190);
  }
else if (condit.contains("Light rain")) {
    image(LightRain, width-270, 200);
    text("Laka kiša", width-250, 180);
  }
else if (condit.contains("Rain")) {
    image(Rain, width-270, 200);
    text("Kiša", width-230, 180);
  }

for (int t = 1; t <= 40; t++) {
    if (condit.contains("temp:'" + t + "'")) {
      println("current temp: " + t);
      weatherstatus = t;
      break;
    }
  }

textSize(52);
  text(weatherstatus + "°", width-230, 106);
}