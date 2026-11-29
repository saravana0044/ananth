// C++ code
//

int trigPin = 10;
int echoPin = 9;
long time;
float distance;

void setup()
{
  pinMode(trigPin, OUTPUT); // SETTING OUTPUT PIN
  pinMode(echoPin, INPUT); // SETTING INPUT PIN
  Serial.begin(9600); // INITIALISING THE COMMUNICATION
}

void loop()
{
  digitalWrite(trigPin,LOW);
  delayMicroseconds(2);

  // transmitting sound for 10 microseconds
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(10, LOW);

  // calculating distance
  time=pulseIn(echoPin , HIGH);
  Serial.print("time: ");
  Serial.println(time);
  distance = time * 0.0343/2;

  // Printing out the final output => distance
  Serial.print("Distance:");
  Serial.println(distance);

}